#!/usr/bin/env python3
"""Archive a screened policy document and append its coded extraction."""
import argparse
import csv
from datetime import date
import fcntl
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
from urllib.parse import urlparse
from xml.etree import ElementTree
from zipfile import ZipFile


POLICY_SHEET = "Policy Variables"
SOURCE_SHEET = "Sources"
POLICY_HEADER = (
    "Policy ID,Source Document ID,Title,Issue Authority,Issue Date,Implementation Type,"
    "Implementation Date,Administrative Status,End Date,Eligible Population,Previous Status,"
    "Previous Rule,Duration Type,Active Duration,Primary Domain,Secondary Domain,Policy Lever,"
    "Domain-Specific Direction,Direction Note,Political Direction,Design Magnitude,"
    "Quantitative Magnitude,Elapsed Months"
).split(",")
SOURCE_HEADER = ["Record", "Variables supported", "Source locator", "Official reference",
                 "Evidence and coding rationale"]
POLICY_KEYS = (
    "title issue_authority issue_date implementation_type implementation_date "
    "administrative_status end_date eligible_population previous_status previous_rule "
    "duration_type active_duration primary_domain secondary_domain policy_lever "
    "domain_specific_direction direction_note political_direction design_magnitude "
    "quantitative_magnitude"
).split()
ENDED = {"Repealed / Revoked", "Superseded / Replaced", "Expired / Lapsed"}
UNIMPLEMENTED = {"Enacted – Not commenced", "Proposed / Withdrawn"}
EXCEL_EPOCH = date(1899, 12, 30)
ID_PATTERN = r"{prefix}-\d{{6}}"


def grid(cli, *args):
    result = subprocess.run([cli, *map(str, args)], capture_output=True, text=True)
    if result.returncode:
        raise ValueError(f"gridcraft-cli {args[0]} failed: {result.stderr.strip() or result.stdout.strip()}")
    return result.stdout


def sheet_csv(cli, workbook, sheet, cell_range, *, formulas=False):
    args = ["cat", workbook, "--sheet", sheet, "--range", cell_range, "--csv"]
    if formulas:
        args.append("--formulas")
    return grid(cli, *args)


def next_id(existing, prefix):
    return max((int(value.split("-")[1]) for value in existing
                if re.fullmatch(ID_PATTERN.format(prefix=prefix), value)), default=0) + 1


def normalized_title(value):
    return " ".join(value.casefold().split())


def text(record, key):
    value = record.get(key)
    if not isinstance(value, str) or not value.strip() or "\n" in value or "\r" in value:
        raise ValueError(f"{key} must be a non-empty, single-line string")
    if value.startswith("="):
        raise ValueError(f"{key} cannot begin with an Excel formula")
    return value


def reference(record):
    title = text(record, "reference")
    url = text(record, "url")
    parsed = urlparse(url)
    if parsed.scheme not in {"https", "http"} or not parsed.netloc:
        raise ValueError(f"Expected an official source URL: {url}")
    return title, url


def excel_date(value, *, optional=False, implementation=False):
    if (optional and value == "") or value == "N/A" or (implementation and value == "Not Implemented"):
        return value
    if re.fullmatch(r"\d{4}/\d{2}/\?\?", value):
        date.fromisoformat(value[:7].replace("/", "-") + "-01")
        return value
    if not re.fullmatch(r"\d{4}/\d{2}/\d{2}", value):
        raise ValueError(f"Invalid date {value!r}; use YYYY/MM/DD, YYYY/MM/?? or N/A")
    return (date.fromisoformat(value.replace("/", "-")) - EXCEL_EPOCH).days


def policy_row(policy, policy_id, document_id, document, row):
    values = {key: text(policy, key) for key in POLICY_KEYS
              if key not in {"issue_authority", "issue_date", "end_date", "active_duration"}}
    for key in ("issue_authority", "issue_date"):
        values[key] = text(policy if key in policy else document, key)
    status = values["administrative_status"]
    if status not in ENDED | UNIMPLEMENTED | {"In force", "Partially in force"}:
        raise ValueError(f"{policy_id}: unrecognised administrative status {status!r}")
    if values["implementation_type"] not in {"Single-date", "Phased"}:
        raise ValueError(f"{policy_id}: implementation_type must be Single-date or Phased")
    if status not in ENDED and policy.get("end_date"):
        raise ValueError(f"{policy_id}: end_date only applies to ended policies")
    values["issue_date"] = excel_date(values["issue_date"])
    start = excel_date(values["implementation_date"], implementation=True)
    end = excel_date(text(policy, "end_date") if status in ENDED else "", optional=True)
    if isinstance(start, int) and isinstance(end, int) and end < start:
        raise ValueError(f"{policy_id}: end date precedes implementation")
    if (start == "Not Implemented") != (status in UNIMPLEMENTED):
        raise ValueError(f"{policy_id}: use Not Implemented only for unimplemented policies")
    months = None
    if status in UNIMPLEMENTED:
        months = 0
        duration = "0 (Not implemented)"
    elif isinstance(start, int) and isinstance(end, int):
        months = f'=DATEDIF(H{row},J{row},"m")'
        duration = f'=X{row}&" completed months"'
    elif isinstance(start, int) and status not in ENDED:
        months = f'=DATEDIF(H{row},$C$5,"m")'
        duration = f'="Ongoing since "&TEXT(H{row},"yyyy/mm/dd")&" (right-censored)"'
    else:
        duration = text(policy, "active_duration")
    if "active_duration" in policy:
        duration = text(policy, "active_duration")
    values.update(implementation_date=start, end_date=end, active_duration=duration)
    return [policy_id, document_id, *(values[key] for key in POLICY_KEYS), months]


def source_row(source, document_id, policy_ids):
    indexes = source.get("policies", [])
    if not isinstance(indexes, list) or any(
        type(index) is not int or not 1 <= index <= len(policy_ids) for index in indexes
    ):
        raise ValueError("Evidence policies must be a list of 1-based policy positions")
    ids = [policy_ids[index - 1] for index in dict.fromkeys(indexes)]
    if not ids or source.get("document"):
        ids.insert(0, document_id)
    title, url = reference(source)
    return (["; ".join(ids), text(source, "variables"), text(source, "locator"),
             title, text(source, "note")], url)


def revised_index(index, document, document_id):
    title = text(document, "title")
    authority = text(document, "issue_authority")
    issue_date = text(document, "issue_date")
    excel_date(issue_date)
    if "|" in title + authority or "[" in title or "]" in title:
        raise ValueError("Document title and authority must fit the Markdown index table")
    instrument = document.get("statutory_instrument")
    if instrument is not None and (not isinstance(instrument, str)
                                   or not re.fullmatch(r"\d{4}/\d+", instrument)):
        raise ValueError("statutory_instrument must use YYYY/number")
    rows = [line for line in index.splitlines() if re.match(r"\| DOC-\d{6} \|", line)]
    for line in rows:
        prior = re.search(r"\| (DOC-\d{6}) \| \[(.*?)\]\(", line)
        if not prior:
            raise ValueError("Unexpected document index row format")
        prior_id, name = prior.groups()
        prior_title = re.sub(r" \(S\.I\. \d{4}/\d+\)$", "", name)
        if ((instrument and f"(S.I. {instrument})" in name)
                or normalized_title(title) == normalized_title(prior_title)):
            raise ValueError(f"Duplicate document: {prior_id} — {name}")
    label = f"{title} (S.I. {instrument})" if instrument else title
    path = f"Policy%20Docs/{document_id}.md"
    entry = f"| {document_id} | [{label}]({path}) | {issue_date} | {authority} |"
    pivot = "\n[Policy data extraction workbook]"
    if index.count(pivot) != 1 or "\n## Sources\n" not in index:
        raise ValueError("Unexpected document index layout")
    title, url = reference(document)
    note = text(document, "index_note")
    sources = (f"- {document_id}. [{title}]({url}); "
               f"[archived Markdown]({path}). {note}")
    return index.replace(pivot, entry + "\n" + pivot).rstrip() + "\n" + sources + "\n"


def append_workbook(cli, workbook, staged, commands_path, first_policy, first_source, policy_rows, sources):
    commands = []

    def add(command, **params):
        commands.append({"command": command, "params": params})

    if policy_rows:
        add("selection.set", range=f"B{first_policy - 1}:X{first_policy - 1}")
        add("edit.formatPainter")
        last_policy = first_policy + len(policy_rows) - 1
        add("edit.formatPainter", apply=f"B{first_policy}:X{last_policy}")
        add("range.setValues", range=f"B{first_policy}:X{last_policy}", values=policy_rows, parse=False)
        add("home.rowHeight", rows=f"{first_policy}:{last_policy}", points=112)

    add("sheet.activate", sheet=SOURCE_SHEET)
    for row, (values, url) in enumerate(sources, first_source):
        add("selection.set", range=f"A{first_source - 1}:F{first_source - 1}")
        add("edit.formatPainter")
        add("edit.formatPainter", apply=f"A{row}:F{row}")
        add("range.setValues", range=f"B{row}:F{row}", values=[values], parse=False)
        add("insert.link", cell=f"E{row}", target=url, text=values[3])
    add("home.rowHeight", rows=f"{first_source}:{first_source + len(sources) - 1}", points=88)
    add("selection.set", range="A1")
    add("sheet.activate", sheet=POLICY_SHEET)
    add("selection.set", range="A1")

    commands_path.write_text("\n".join(map(json.dumps, commands)) + "\n", encoding="utf-8")
    grid(cli, "run", "--in", workbook, "--script", commands_path, "--out", staged, "--quiet")


def hyperlinks(workbook):
    with ZipFile(workbook) as archive:
        sheet = ElementTree.fromstring(archive.read("xl/worksheets/sheet2.xml"))
        rels = ElementTree.fromstring(archive.read("xl/worksheets/_rels/sheet2.xml.rels"))
    targets = {link.attrib["Id"]: link.attrib["Target"] for link in rels}
    namespace = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
    return {link.attrib["ref"]: targets[link.attrib[f"{{{namespace}}}id"]]
            for link in sheet.findall(".//{*}hyperlink")}


def expected_display(value, *, date_cell):
    if value is None:
        return ""
    if date_cell and isinstance(value, int):
        return date.fromordinal(EXCEL_EPOCH.toordinal() + value).strftime("%Y/%m/%d")
    return str(value)


def verify_workbook(cli, workbook, staged, first_policy, first_source, policy_rows, sources):
    for sheet, existing in ((POLICY_SHEET, f"A1:X{first_policy - 1}"),
                            (SOURCE_SHEET, f"A1:F{first_source - 1}")):
        for formulas in (False, True):
            if (sheet_csv(cli, workbook, sheet, existing, formulas=formulas)
                    != sheet_csv(cli, staged, sheet, existing, formulas=formulas)):
                raise ValueError(f"Existing workbook content changed in {sheet}")
    if policy_rows:
        csv_text = sheet_csv(cli, staged, POLICY_SHEET,
                             f"B{first_policy}:X{first_policy + len(policy_rows) - 1}", formulas=True)
        for actual, expected in zip(csv.reader(csv_text.splitlines()), policy_rows, strict=True):
            if actual != [expected_display(value, date_cell=column in {"Issue Date", "Implementation Date", "End Date"})
                          for column, value in zip(POLICY_HEADER, expected, strict=True)]:
                raise ValueError(f"New workbook row did not round-trip: {expected[0]}")
        values = sheet_csv(cli, staged, POLICY_SHEET,
                           f"O{first_policy}:X{first_policy + len(policy_rows) - 1}")
        for row in csv.reader(values.splitlines()):
            if row[0].startswith(("#NUM!", "#VALUE!", "#REF!", "#NAME?", "#DIV/0!")) or (
                row[-1] and not row[-1].isdigit()
            ):
                raise ValueError("New duration formula did not calculate; check dates and workbook cutoff")
    csv_text = sheet_csv(cli, staged, SOURCE_SHEET, f"B{first_source}:F{first_source + len(sources) - 1}")
    if list(csv.reader(csv_text.splitlines())) != [values for values, _ in sources]:
        raise ValueError("New workbook evidence rows did not round-trip")
    expected = hyperlinks(workbook)
    expected.update({f"E{row}": url for row, (_, url) in enumerate(sources, first_source)})
    if hyperlinks(staged) != expected:
        raise ValueError("Workbook source hyperlinks did not round-trip")


def ingest(args, root):
    workbook = root / "policy-data-extraction.xlsx"
    index_path = root / "Index - Policy Docs.md"
    archive_dir = root / "Policy Docs"
    original = args.input.resolve(strict=True)
    if original.suffix.lower() != ".md" or not original.is_relative_to(root) or (
        archive_dir in original.parents or original == index_path
    ):
        raise ValueError("Input must be an unarchived Markdown file in the project")
    if original.relative_to(root).parts[0] in {".git", ".agents"}:
        raise ValueError("Input cannot be a repository internals or skill file")

    data = json.loads(args.extraction.read_text(encoding="utf-8"))
    document = data["document"]
    index = index_path.read_text(encoding="utf-8")
    ids = re.findall(r"(?m)^\| (DOC-\d{6}) \|", index)
    ids += [path.stem for path in archive_dir.glob("DOC-*.md")]
    document_id = f"DOC-{next_id(ids, 'DOC'):06d}"
    new_index = revised_index(index, document, document_id)

    cli = args.gridcraft
    sheets = json.loads(grid(cli, "info", workbook, "--json"))["sheets"]
    if [sheet["name"] for sheet in sheets] != [POLICY_SHEET, SOURCE_SHEET]:
        raise ValueError("Unexpected workbook sheet layout")
    first_policy, first_source = [int(re.search(r"\d+$", sheet["usedRange"])[0]) + 1 for sheet in sheets]
    for sheet, cells, header in ((POLICY_SHEET, "B7:X7", POLICY_HEADER),
                                 (SOURCE_SHEET, "B5:F5", SOURCE_HEADER)):
        if next(csv.reader(sheet_csv(cli, workbook, sheet, cells).splitlines())) != header:
            raise ValueError(f"Unexpected workbook columns in {sheet}")

    ids = [line.strip() for line in sheet_csv(cli, workbook, POLICY_SHEET, f"B8:B{first_policy - 1}").splitlines()]
    first_id = next_id(ids, "POL")
    policy_ids = [f"POL-{first_id + offset:06d}" for offset in range(len(data["policies"]))]
    policies = [policy_row(policy, policy_id, document_id, document, first_policy + offset)
                for offset, (policy, policy_id) in enumerate(zip(data["policies"], policy_ids, strict=True))]
    sources = [source_row(source, document_id, policy_ids) for source in data["sources"]]
    if not sources or not any(document_id in values[0].split("; ") for values, _ in sources):
        raise ValueError("Supply at least one evidence row for the document")
    if any(not any(policy_id in values[0].split("; ") for values, _ in sources) for policy_id in policy_ids):
        raise ValueError("Supply at least one evidence row for each policy")

    body = (args.markdown or original).read_text(encoding="utf-8").rstrip()
    if not body:
        raise ValueError("The archived document would be empty")
    title, url = reference(document)
    if f"]({url})" not in body:
        entry = f"- [{title}]({url})."
        heading = re.search(r"(?m)^## Sources[ \t]*$", body)
        if heading:
            body = body[:heading.end()] + f"\n\n{entry}" + body[heading.end():]
        else:
            body += f"\n\n## Sources\n\n{entry}"
    body += "\n"
    target = archive_dir / f"{document_id}.md"
    if target.exists():
        raise ValueError(f"Archive already exists: {target}")

    # Stage beside the project files so each final replacement is atomic.
    with tempfile.TemporaryDirectory(prefix=".policy-ingest-", dir=root) as scratch:
        temp = Path(scratch)
        staged = temp / workbook.name
        append_workbook(cli, workbook, staged, temp / "commands.jsonl",
                        first_policy, first_source, policies, sources)
        verify_workbook(cli, workbook, staged, first_policy, first_source, policies, sources)
        print(f"{document_id}: {document['title']}")
        print(f"Policies: {', '.join(policy_ids) or 'none'}; evidence rows: {len(sources)}")
        if args.dry_run:
            print("Dry run: verified workbook; no project files changed.")
            return

        staged_index = temp / index_path.name
        staged_document = temp / target.name
        staged_index.write_text(new_index, encoding="utf-8")
        staged_document.write_text(body, encoding="utf-8")
        replacements = [(staged_document, target), (staged_index, index_path), (staged, workbook)]
        backups = {}
        for _, destination in replacements:
            if destination.exists():
                backups[destination] = Path(shutil.copy2(destination, temp / f"{destination.name}.bak"))
        installed = []
        try:
            for source, destination in replacements:
                source.replace(destination)
                installed.append(destination)
            original.unlink()
        except BaseException:
            for destination in reversed(installed):
                if destination in backups:
                    backups[destination].replace(destination)
                else:
                    destination.unlink()
            raise
    print(f"Archived: {target.relative_to(root)}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="original Markdown file in the project")
    parser.add_argument("extraction", type=Path, help="JSON file with document, policies and evidence")
    parser.add_argument("--markdown", type=Path, help="prepared Markdown copy if different from the original")
    parser.add_argument("--gridcraft", default=os.environ.get("GRIDCRAFT_CLI", "gridcraft-cli"))
    parser.add_argument("--dry-run", action="store_true", help="stage and verify without changing project files")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[4]
    try:
        # Keep concurrent importer runs from assigning the same IDs.
        fd = os.open(root, os.O_RDONLY | os.O_DIRECTORY)
        try:
            fcntl.flock(fd, fcntl.LOCK_EX)
            ingest(args, root)
        finally:
            os.close(fd)
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.exit(1, f"ingest: {error}\n")


if __name__ == "__main__":
    main()

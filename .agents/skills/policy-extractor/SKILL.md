---
name: policy-extractor
description: Ingest a supplied policy document into the England healthcare policy thesis, screen and code its interventions, and update the policy index and extraction workbook.
---

# Policy extractor

1. Read `Methodology.md`, `Policy Variables.md`, `Index - Policy Docs.md`, both sheets of `policy-data-extraction.xlsx`, and the supplied Markdown document. Check the index for duplicates by instrument number and title. If the source is already indexed, report its `DOC-` ID and stop.
2. Verify the operative provisions, previous rules, dates, territorial application and later status against authoritative sources. Apply the study criteria to each distinct intervention. In particular, check whether technical amendments change an operative rule or only update a reference. Record the reasoning and citations even when the document yields no policy.
3. Put the coding decisions in a temporary JSON extraction file using [the input guide](extraction-input.md). Use the supplied Markdown as the archive body, or prepare a cleaned copy and pass `--markdown` with its path. Keep the substantive source text and existing evidence. The importer appends the official source reference. The original input must be an unarchived `.md` in the project; if necessary, copy the attachment into the project first.
4. From the project root, run the importer with `--dry-run`, review the assigned IDs and verification output, then run the same command without `--dry-run`:

   ```sh
   python .agents/skills/policy-extractor/scripts/ingest.py input.md /path/to/extraction.json --dry-run
   python .agents/skills/policy-extractor/scripts/ingest.py input.md /path/to/extraction.json
   ```

   The importer checks for duplicates again, assigns IDs, stages and verifies workbook changes, then archives the input under `Policy Docs/`, updates the index and workbook, and removes the original input. Use it for documents that yield zero policies as well.

5. Review the archived Markdown, index diff and workbook rows. Stage and commit only the ingestion changes: the archived document, `Index - Policy Docs.md`, `policy-data-extraction.xlsx`, and the original's removal if it was tracked.

## GridCraft CLI

The importer uses `gridcraft-cli` on `PATH`. If it is installed elsewhere, pass `--gridcraft /path/to/gridcraft-cli` on both runs or set `GRIDCRAFT_CLI`. If only the Linux GridCraft AppImage is installed, extract it in a temporary directory and use `squashfs-root/usr/bin/gridcraft-cli` from that directory. Check it with `gridcraft-cli version`.
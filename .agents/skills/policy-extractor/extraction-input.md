# Extraction input

Save a UTF-8 JSON object with `document`, `policies`, and `sources`. All text fields are single-line strings. Use the labels in `Policy Variables.md`.

```json
{
  "document": {
    "title": "The General Medical Council (Constitution of Panels and Investigation Committee) (Amendment) Rules Order of Council 2009",
    "statutory_instrument": "2009/2751",
    "issue_date": "2009/10/12",
    "issue_authority": "Lords of Her Majesty’s Most Honourable Privy Council (Order); General Medical Council (scheduled Rules)",
    "reference": "S.I. 2009/2751 as made",
    "url": "https://www.legislation.gov.uk/uksi/2009/2751/pdfs/uksi_20092751_en.pdf",
    "index_note": "Schedule rule 2(1) revised lay eligibility; rule 2(2) updated the name of the Registration Panel."
  },
  "policies": [
    {
      "title": "GMC lay eligibility for panels and the Investigation Committee (rule 2)",
      "implementation_type": "Single-date",
      "implementation_date": "2009/11/16",
      "administrative_status": "Superseded / Replaced",
      "end_date": "2015/12/31",
      "eligible_population": "Patients / Public: prospective and serving lay panellists for GMC panels and the Investigation Committee. UK-wide, including England.",
      "previous_status": "Amended / Extended",
      "previous_rule": "Rule 2 excluded registered medical practitioners and holders of a registerable qualification; it did not expressly exclude former registrants.",
      "duration_type": "Indefinite",
      "primary_domain": "Workforce Training, Regulation & Staffing",
      "secondary_domain": "None",
      "policy_lever": "Regulation, Licensing & Inspection",
      "domain_specific_direction": "Contractionary / Restrictive",
      "direction_note": "Explicitly excludes anyone who has ever held provisional, full or limited registration.",
      "political_direction": "Technocratic / Non-Partisan",
      "design_magnitude": "Incremental / Minor",
      "quantitative_magnitude": "Qualitative / Non-numeric"
    }
  ],
  "sources": [
    {
      "document": true,
      "policies": [1],
      "variables": "Issue, implementation and operative rule",
      "locator": "S.I. 2009/2751, Order and Schedule rules 1 and 2(1)",
      "reference": "S.I. 2009/2751 as made",
      "url": "https://www.legislation.gov.uk/uksi/2009/2751/pdfs/uksi_20092751_en.pdf",
      "note": "The Order and Rules took effect on 16 November 2009. The amended definition excludes former registrants."
    },
    {
      "policies": [1],
      "variables": "Administrative status and end date",
      "locator": "S.I. 2015/1965, articles 1 and 3(c), Schedule rules 2 and 9(c)",
      "reference": "S.I. 2015/1965 as made",
      "url": "https://www.legislation.gov.uk/uksi/2015/1965/pdfs/uksi_20151965_en.pdf",
      "note": "The 2009 Order and Rules were revoked on 31 December 2015; the replacement rules initially retained the definition."
    }
  ]
}
```

- Use the published title without the parenthetical S.I. citation; the importer adds it to the index. Omit `statutory_instrument` for other document types. Include source links in `index_note` if it discusses evidence beyond the official document.
- Policy rows inherit the document's `issue_date` and `issue_authority` unless overridden. Enter dates as `YYYY/MM/DD`, `YYYY/MM/??`, or `N/A`; use `Not Implemented` for unimplemented policies. Supply `end_date` for ended policies. The importer calculates elapsed months from exact dates using the workbook's `Status verified on` date for ongoing policies. Supply `active_duration` when the dates are insufficient for a formula, or to describe a partial status that needs more detail.
- Evidence `policies` lists 1-based positions within the input, rather than workbook IDs. Omit it for document-only evidence or set `document: true` to cite the document and specified policies in the same row. Provide at least one evidence row for the document and for each policy, with as many additional rows as needed to support the extraction.
- Use `"policies": []` if screening finds no distinct intervention. Include a document-level evidence row explaining that decision.
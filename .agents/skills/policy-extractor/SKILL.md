# policy-extractor
---
**Discription:** "This skill extracts policies from policy documents provided by the user."
---
**Tools to use:** 
- `gridcraft-cli`
---
**Steps:**
1. Read these files:
	- `Methodology.md`
	- `Policy Variables.md`
	- `Index - Policy Docs.md`
	- `policy-data-extraction.xlsx`
2. Read the markdown document that user mentioned ("user: Ingest this document.").
3. If the provided document is a duplication of another document in `Index - Policy Docs.md`, stop the process and inform the user; otherwise go to the next step.
4. Replace and rename the ingested document to the `Policy Docs` folder and rename it based on the `DOC-XXXXXX` rule.
5. Search the web for information if needed.
6. Extract policie(s) from the document (if any present).
7. Update these files:
	- `Index - Policy Docs.md`
	- `policy-data-extraction.xlsx`
8. Commit changes to git.

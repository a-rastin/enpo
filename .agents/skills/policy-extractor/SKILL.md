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
3. Search the web for information if needed.
4. Extract policie(s) from the document (if any present).
5. Update these files:
	- `Index - Policy Docs.md`
	- `policy-data-extraction.xlsx`
6. Commit changes to git.
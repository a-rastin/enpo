---
type: Document
title: Policy Variables
description: Policy ID
resource: http://localhost:3000/doc/policy-variables-iIywXtOXgQ
status: stable
generated:
  by: human:amirali@outline.test
  at: '2026-12-10T01:04:30.832Z'
---

# Policy Variables

* Policy ID
* Source Document ID
* Title
* Issue Authority
* Issue Date
* Implementation Type
* Implementation Date
* Administrative Status
* Eligible Population
* Previous Status
* Duration Type
* Active Duration
* Primary Domain
* Secondary Domain
* Policy Lever
* Domain-Specific Direction
* Political Direction
* Design Magnitude
* Quantitative Magnitude


---

## Policy ID

* A simple format `**POL-000001**`**.** 
* Assign it once and keep it when you correct a date, find another source, or revise a direction code.


---

## Source Document ID

* A simple format `DOC-000001`.
* The same document can provide evidence for several `Policy ID`.
* Record this ID also in `index.md`.


---

## Title

* `Title` is the name of the intervention identified by `Policy ID`.
* If the intervention has a short, distinctive official name, use that.
* If the intervention is one provision in a broader Act; then name the specific intervention (e.g. the source register holds the published title National Health Service and Community Care Act 1990, and the evidence record identifies section 4. you record `1990 Act, section 4`).
* It is not mandatory to be unique.


---

## Issue Authority

* If the issue was a jointly issued policy, record all of the bodies.
* If the authorship was unclear, then search the web for the authority and if you couldn’t verify it after search, then record `N/A`.
* Authorities: Crown in Council, Parliament, Government Departments, National NHS bodies, Subnational NHS bodies, Regulators and statutory standards bodies, Local government, Healthcare providers, Courts and tribunals, Collective bargaining parties, international authorities.


---

## Issue Date

* Record the exact date as YYYY/MM/DD.
* If only year and month was mentioned in the document, it is enough for the project, just record then as YYYY/MM/?? .
* If the issue date was not present in the document, search the web for accurate date. If you couldn’t find, record `N/A`.


---

## Implementation Type

* Tag each policy as `Single-date` (all provisions take effect on one date) or `Phased` (rolled out across multiple dates, regions, provider types, or cohorts).


---

## Implementation Date

* Record the exact date the policy became legally or operationally active in England as YYYY/MM/DD.
* If only year and month was mentioned in the document, it is enough for the project, just record then as YYYY/MM/?? .
* If the implementation date was not present in the document, search the web for accurate date. If you couldn’t find, record `N/A`.
* If a UK-wide policy took effect on different dates across nations (especially post-1999 devolution), record the England date.
* If the policy was enacted/announced but never took effect (e.g., uncommenced or repealed before commencement), record `Not Implemented`.
* If policy is a`Phased` type, consider the implementation of the first phase for the whole policy.


---

## Administrative Status

* Record the policy's operational/legal status in England as of 2026 using one controlled label:
  * `In force`
  * `Partially in force` (specify which provisions/phases remain active)
  * `Repealed / Revoked`
  * `Superseded / Replaced`
  * `Expired / Lapsed`
  * `Enacted – Not commenced`
  * `Proposed / Withdrawn`
* If `Repealed / Revoked`, `Superseded / Replaced`, or `Expired / Lapsed`, record the **End Date** (`YYYY/MM/DD`, `YYYY/MM/??`, or `N/A`) .


---

## Eligible Population

* Record the `Primary Target Group(s)`and classify who the operative rule directly acts on:
  * Medical workforce: Specify exact grades, contracts, or roles (e.g., NHS consultants, junior/resident doctors, GP partners, salaried GPs, all NHS-employed medical doctors).
  * Patients / Public: Specify exact cohorts (e.g., all NHS patients in England, elective referral-to-treatment patients, adults aged 60+, low-income/exempt prescription holders).
  * Institutions / Bodies (if no individuals are directly targeted): Name the regulated entities (e.g., NHS Acute Trusts, ICBs, former CCGs/PCTs).
  * Geographic & Devolved Scope (Special geographic area, special city).


---

## Previous Status

* Describe the operative rule, entitlement, obligation, or institutional arrangement in England immediately prior to this policy's `Implementation Date` using one label:
  * `No prior policy (New)` — no comparable national rule or body existed previously.
  * `Amended / Extended` — adjusts thresholds, rates, or scope of an existing policy (state prior parameter/value if known).
  * `Replaced / Repealed prior policy` — replaces or abolishes an earlier arrangement (cite prior `Policy ID` or instrument name).
  * `Reverted / Restored` — restores an earlier pre-existing rule.
  * `Unclear` — prior baseline could not be verified from the knowledge-base or web search.


---

## Duration Type

* `Indefinite`  — enacted without a built-in sunset date.
* `Time-limited` — includes an explicit end date, sunset clause, pilot window, or annual cycle (e.g., an annual medical pay award or a 2-year pilot).
* `One-off` — Single-event allocation or structural action with no ongoing operative rule period.


---

## Active Duration

* If ended (Repealed, Superseded, Expired): Calculate from Effective Date to End Date and record in months (or years and months, e.g., 36 months / 3 years).
* If still In force in 2026: Record Ongoing (active since YYYY/MM/DD; right-censored at 2026) alongside the elapsed duration up to 2026.
* If Enacted – Not commenced or Proposed / Withdrawn: Record 0 (Not implemented).
* If precision is partial (e.g., YYYY/MM/??): Record approximate months/years with \~ (e.g., \~48 months).


---

## Primary Domain

* Select **one** controlled label representing the **first-order operative area** directly changed by the intervention (do not code downstream intended effects or target populations, which belong in `Eligible Population`):
  * `Workforce Pay, Pensions & Contracts` — doctor pay awards, national contracts, allowances, and NHS pension rules.
  * `Workforce Training, Regulation & Staffing` — medical education/training places, working-time limits, professional regulation, and recruitment/visa rules.
  * `Healthcare Financing & Resource Allocation` — national funding settlements, capitation formulas, provider payment/tariff rules, and capital allocations.
  * `Governance, Commissioning & Structure` — creation, abolition, or restructuring of NHS commissioning, oversight, and provider bodies.
  * `Access, Waiting Times & Service Standards` — statutory/operational waiting-time targets, patient rights, and referral/choice standards.
  * `Patient Charges, Coverage & Cost-Sharing` — NHS prescription, dental, optical, or eligibility/overseas charging rules and exemptions.
  * `Care Quality, Safety & Inspection` — clinical standards, inspection/regulatory regimes, clinical governance, and patient safety duties.
  * `Market Structure & Private Provision` — provider competition, procurement rules, independent-sector contracting, and private income caps.
  * `Service Delivery, Digital & Public Health` — care-delivery models, digital/data mandates, and public health/prevention responsibilities.
  * `Other (Specify)` — use only if none of the above fit; record a brief note.
* If a single `Source Document ID` (`DOC-xxxxxx`) introduces distinct interventions in different domains, split them into separate `Policy ID` entries rather than combining them into one record.


---

## Secondary Domain

* Record **one** controlled label from the same `Primary Domain` list **only** if the intervention contains a **direct, explicit second operative mechanism** in a different domain (not an indirect or hoped-for effect).
* Must not duplicate `Primary Domain`.
* If no distinct secondary mechanism exists, record `None`.


---

## Policy Lever

* Select **one** controlled label representing the primary operational instrument used by the intervention:
  * `Primary / Secondary Legislation` — Acts of Parliament or Statutory Instruments creating binding legal duties, powers, or statutory bodies.
  * `Pay, Contract & Terms Agreement` — DDRB/pay-review awards, national medical contracts (e.g., consultant, GP, resident doctor), and pension terms.
  * `Financing & Tariff Mechanism` — NHS funding settlements, capitation formulas, provider payment tariffs (e.g., PbR), or financial incentive schemes (e.g., QOF).
  * `Operational Target & Mandate` — national performance standards, waiting-time targets, or mandatory NHS operational directives.
  * `Regulation, Licensing & Inspection` — professional or institutional regulatory standards, licensing, revalidation, and inspection regimes.
  * `Patient Cost-Sharing & Eligibility Rule` — prescription, dental, optical, or overseas visitor fee schedules and exemption rules.
  * `Guidance, Strategy & Voluntary Compact` — non-binding White Papers, national strategies, or clinical/operational guidance without statutory or contractual force.


---

## Domain-Specific Direction

* Code the **net direction of the operative rule** relative to the `Previous Status` baseline, using one controlled label plus a brief **Direction Note** (e.g., `"+3.5% basic pay"`, `"+£0.25 prescription charge"`):
  * `Expansionary / Strengthening` — increases funding or real/nominal doctor pay, expands patient entitlements/exemptions, adds workforce capacity/protections, or strengthens access/safety guarantees.
  * `Contractionary / Restrictive` — reduces funding or pay, narrows patient eligibility, increases patient out-of-pocket charges, or weakens/removes protections or standards.
  * `Restructuring / Reallocative` — reorganises NHS governance, shifts functions/budgets between bodies, or alters market/contractual rules without a clear net expansion or contraction.
  * `Neutral / Technical` — administrative alignment, codification of existing practice, or offsetting changes.
  * `Mixed / Unclear` — contains opposing directional elements within the same `Policy ID` or cannot be verified.
* **Sign Convention for Patient Charges:** An increase in patient co-payments/prescription fees is coded `Contractionary / Restrictive` (reduces financial protection); an expansion of fee exemptions is coded `Expansionary / Strengthening`.


---

## Political Direction

* Record the **policy orientation** (and optionally the governing administration at `Implementation Date`):
  * `State-Led / Public Provision` — expands direct NHS public provision, central planning, or statutory integration.
  * `Marketisation / Competition & Choice` — introduces or expands internal markets, purchaser–provider splits, independent-sector contracting, or patient choice.
  * `Decentralisation / Localism` — devolves commissioning, budgetary, or operational autonomy to local/regional NHS bodies or local government.
  * `Fiscal Restraint / Efficiency` — prioritises cost containment, pay restraint, efficiency savings, or tighter eligibility.
  * `Technocratic / Non-Partisan` — clinical, safety, or professional regulatory measures without a clear ideological orientation (e.g., GMC revalidation, NICE clinical standards).
  * `Unclear` — orientation cannot be determined from the record.


---

## Design Magnitude

* Classify the structural scope of the policy in England using one ordinal label:
  * `Transformative / System-Wide` — overhauls national NHS architecture, statutory governance, or core national medical contracts across England.
  * `Moderate / Substantive` — introduces a major new national target, funding stream, regulatory regime, or meaningful contractual/charging revision without system-wide overhaul.
  * `Incremental / Minor` — routine annual uprating (e.g., standard inflation/fee adjustment), narrow cohort tweak, or limited guidance.


---

## Quantitative Magnitude

* Record the **exact headline numeric parameter and unit** directly stated in the policy (e.g., `+4.5% basic pay`, `£2.1B/year`, `18 weeks max wait`, `£9.90 per item`).
* For monetary figures, state whether the source reports them as `Nominal` or `Real (Inflation-adjusted)`.
* If the intervention is purely structural or qualitative with no numeric parameter, record `Qualitative / Non-numeric`.
* If a numeric parameter applies but cannot be verified from sources, record `N/A`.
# Healthcare Policy and NHS Outcomes in England, 1975–2026

This Master of Public Health (MPH) thesis examines how healthcare policy changes applicable to England are associated with selected outcomes for patients, the public, and doctors working in the National Health Service (NHS). The study combines a historical review of policy documents with a retrospective longitudinal ecological analysis of national outcome data.

## Study scope and design

The policy review covers interventions issued or implemented from 1 January 1975 through 31 December 2026. An intervention is eligible if it changes an operative rule, entitlement, obligation, resource allocation, or institutional arrangement and its applicability to England can be verified. UK-wide policies are assessed using their implementation dates in England.

The study aims to describe how policies vary by timing, domain, mechanism, direction, and magnitude; document trends in the seven outcomes; and examine whether those trends are associated with policy changes. Each outcome is analysed over its own period of comparable data, which may cover only part of the policy review window.

## Outcome measures

| Area | Measure | Data source |
| --- | --- | --- |
| Access to elective care | Median wait on incomplete consultant-led referral-to-treatment pathways and percentage waiting more than 18 weeks | NHS England referral-to-treatment statistics |
| Inpatient care experience | Weighted percentage of adult inpatients rating their overall experience 9 or 10 out of 10 | Care Quality Commission Adult Inpatient Survey |
| Public satisfaction with the NHS | Weighted percentage of adults in England who report being very or quite satisfied with the way the NHS runs | British Social Attitudes survey |
| Prescription charges | Percentage of NHS community prescription items for which a charge was paid at dispensing | NHS Business Services Authority Prescription Cost Analysis |
| Doctors’ basic pay | Inflation-adjusted annual basic pay per full-time equivalent, by grade | NHS England NHS Staff Earnings Estimates and UK all-items CPIH |
| Doctors’ workforce exits | Annual percentage of doctors leaving the covered Hospital and Community Health Services workforce, relative to the starting headcount | NHS England workforce turnover statistics |
| Doctors’ job satisfaction | Percentage satisfied or very satisfied with pay, the specific item used for this outcome in the methodology | NHS Staff Survey, national Medical & Dental occupational group |

## Research workflow

1. **Find and screen policy documents.** Use official legislation, parliamentary, government, and NHS sources. Register each source document under a `DOC-` identifier in the policy document index.
2. **Code individual interventions.** Assign each distinct intervention a `POL-` identifier in the extraction workbook. A single document may support multiple interventions. Record the first documented phase applicable to England as the start of a phased policy, and cite each extracted fact in the corresponding file’s sources section.
3. **Compile and check outcome series.** Extract comparable national observations, check for duplicates and inconsistent units, and distinguish calendar years, financial years, and survey years. Keep missing observations distinct from zero values.
4. **Describe trends and estimate associations.** Summarise policy characteristics and plot outcome trends. Where the data support it, use interrupted time-series or other longitudinal regression models to estimate associations, with 95% confidence intervals. The analysis plan specifies Python and calls for archiving analysis scripts and software versions.

## Repository guide

| File | Contents |
| --- | --- |
| [Objectives](Objectives.md) | Research objectives, questions, and hypotheses |
| [Methodology](Methodology.md) | Eligibility criteria, extraction procedures, outcome definitions, and statistical analysis plan |
| [Definitions](Definitions.md) | Study terminology and abbreviations |
| [Policy Variables](Policy%20Variables.md) | Coding rules and allowed values for the 19 policy fields |
| [Outcome Variables](Outcome%20Variables.md) | Overview of patient, public, and workforce indicators |
| [Policy Document Index](Index%20-%20Policy%20Docs.md) | Register of source documents, identifiers, and supporting citations |
| [Policy Extraction Workbook](policy-data-extraction.xlsx) | Coded intervention records and supporting sources |
| [Ethical Considerations](Ethical%20Considerations.md) | Planned ethics review, data handling, and reporting commitments |
| [Limitations](Limitations.md) | Constraints on coverage, comparability, and interpretation |

## Ethics and interpretation

The study uses secondary sources and analyses outcomes at the national aggregate level. The protocol calls for submission to the university research ethics committee before final data compilation and analysis.

Results should be interpreted as population-level associations. Overlapping policies, long-term trends, and system-wide shocks can make it difficult to isolate associations with any single intervention. Using the first implementation date for a phased policy may also obscure associations that emerge only after wider rollout.

## License

This repository is licensed under the [Apache License 2.0](LICENSE).

## Sources

The [methodology](Methodology.md) and [references](References.md) identify the datasets and publications used to define the outcome measures. The [policy document index](Index%20-%20Policy%20Docs.md#sources) and the **Sources** sheet in the [extraction workbook](policy-data-extraction.xlsx) record the evidence supporting policy entries.

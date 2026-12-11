---
type: Document
title: Methodology
description: Title
resource: http://localhost:3000/doc/methodology-eE8ywgeUKc
status: stable
generated:
  by: human:amirali@outline.test
  at: '2026-12-10T22:54:37.430Z'
---

# Methodology

## Title

```none
Evaluating the Association Between Healthcare Policy Changes and Physician-Patient Outcomes in England, from 1975 to 2026.
```

## Design

```none
This study will use a retrospective longitudinal ecological design. A historical document review will identify and classify healthcare policy changes applicable to England from 1975 to 2026. Population-level time series will be used to examine associations between policy changes and selected workforce (physicians) and patient outcomes over the period for which comparable data are available for each outcome.
```


---

## Inclusion Criteria

Given the dual nature of the study data (policy documents and outcome time series), inclusion criteria are defined at two levels:

### A. Policy Documents and Interventions Level

* Any separately definable policy intervention that changes an operative rule, entitlement, obligation, resource allocation, or institutional arrangement in the healthcare system and is specifically applicable to England.
* Policies issued or implemented between 1975 and 2026 (1975/01/01 to 2026/12/31) for which an official document or verifiable authoritative source is available to confirm the title, issuing authority, date, and operative content.

### B. Outcome Data Level (Patients and Physicians)

* **Official, national, population-level datasets in England providing valid continuous or periodic time series within the study window for the specified indicators, including:** 
  * England-level NHS England statistics on waiting times for incomplete consultant-led referral-to-treatment pathways.
  * England-level CQC Adult Inpatient Survey results for the 0–10 overall experience item, from 2012 onward.
  * BSA survey waves with a usable England-specific estimate or sufficient data to derive one for adults aged 18 years or older, from 1983 onward.
  * Official England community prescription dispensing data that identify items charged at the point of dispensing and the corresponding total item count.
  * Inflation-adjusted annual basic pay per FTE and annual NHS workforce exit rate for physicians in England.
  * Physician job satisfaction data from the NHS Staff Survey from 2003 onward.

## Exclusion Criteria

In this study, screening exclusions are distinguished from policy administrative statuses and missing-data handling:

* **Irremediably incomplete core policy records:** Documents for which the implementation date, issuing authority, or operative provisions cannot be verified even after supplementary web and archive searches will be documented as unclear/unverified and excluded from analyses requiring those missing variables; however, the absence of a secondary attribute will not result in deleting the entire policy record.


---

## Study Population, Sampling Method, and Sample Size

### Study Population

The target population at the policy level comprises all healthcare policies, statutes, regulations, national contracts, operational directives, and structural reforms applicable to England from 1975 to 2026. 

At the outcome level, the target population comprises NHS patients receiving elective and inpatient care, the general public in England, and all medical doctors working in the NHS in England during the periods with available data. 

The accessible population consists of all statutory and policy documents published in official government, parliamentary, Department of Health and Social Care, and national NHS archives, together with accredited national statistical and survey databases accessible to the researcher.

### Sampling Method

For identifying and classifying policies, a census of eligible policy documents and interventions will be conducted; all eligible statutes and policy records from 1975 to 2026 will be systematically retrieved, screened, and coded without random or convenience sampling. 

For outcome variables, due to the ecological nature of the study, complete published national aggregate time series will be extracted from official sources without primary individual-level sampling.

### Sample Size

Because the policy component uses a complete census of eligible documents (1975–2026) and the outcome component relies on secondary national population-level time series for England, standard individual-level sampling formulas (such as cross-sectional prevalence or two-group comparison formulas) do not apply. 

The effective sample size for each analysis will be the number of observed, comparable time points available for that outcome through the study’s data cutoff. The observation period may differ by outcome because the data sources use different reporting periods and survey schedules. 

Rather than fabricating a fixed sample size, once the time series are compiled and policy event density is established, precision and minimum detectable effect sizes will be evaluated based on the number of observed time points, auto-correlation structure, and model degrees of freedom.


---

## Procedures

The study will be executed in the following sequential steps:

### Preparation, Approvals, and Protocol Finalization

Prior to final data extraction and analysis, the study protocol will be submitted to the relevant university ethics committee for review and approval. Folder structures, search keyword lists, and standardized data extraction forms will be finalized.

### Retrieval and Screening of Policy Documents

Statutory and policy documents relevant to healthcare in England from 1975 to 2026 will be retrieved from official UK legislation databases, parliamentary archives, the Department of Health and Social Care, and national NHS bodies. 

Each raw document will be assigned a unique Source Document ID (DOC-000001), and its ID, title, and issue date will be logged in the master project index. 

Documents will then be screened against the operational definition of a "policy" and the inclusion/exclusion criteria, and eligible documents will be converted to standardized Markdown format.

For UK-wide policies (particularly following the 1999 devolution), only interventions whose implementation date and applicability in England can be established will be included.

### Policy Variable Extraction and Coding

Each distinct, separately definable intervention within an included document will be assigned a unique Policy ID (POL-000001). If a single source document introduces distinct interventions across different domains, they will be split into separate policy records. 

Data extraction will follow a standardized 19-variable coding framework: Policy ID, Source Document ID, Title, Issue Authority, Issue Date (YYYY/MM/DD), Implementation Type (Single-date or Phased), Implementation Date in England (using the first documented phase for phased policies), Administrative Status as of 2026 (In force, Partially in force, Repealed / Revoked, Superseded / Replaced, Expired / Lapsed, Enacted – Not commenced, or Proposed / Withdrawn, with End Date where applicable), Eligible Population (medical workforce, patients/public, or institutions), Previous Status, Duration Type (Indefinite, Time-limited, or One-off), Active Duration (months/years or ongoing/right-censored at 2026), Primary Domain (across 10 controlled categories including workforce pay/contracts, training/regulation, financing, governance/structure, access/waiting times, patient charges, care quality/safety, market structure, and service delivery), Secondary Domain, Policy Lever, Domain-Specific Direction (Expansionary / Strengthening, Contractionary / Restrictive, Restructuring / Reallocative, Neutral / Technical, or Mixed / Unclear, coding higher patient charges as contractionary), Political Direction, Design Magnitude (Transformative / System-Wide, Moderate / Substantive, or Incremental / Minor), and Quantitative Magnitude (exact headline numeric parameter, unit, and nominal vs. real status).

Throughout document extraction and web verification, the exact source of every recorded piece of data will be documented at the end of the corresponding file. For quality control, a selected subset of records and ambiguous or borderline cases will be independently re-checked against primary documents to ensure coding consistency across the 51-year span.

For policies implemented in phases, we defined the implementation date as the start date of the first documented phase applicable to England.

### Compilation and Harmonization of Outcome Time Series

Annual (and monthly or quarterly, where available) data for the seven study outcomes will be extracted from official sources:

* **Timely access to elective care:** The primary measure will be the national median number of weeks already waited at month-end on incomplete consultant-led RTT pathways in England, across all treatment functions. The percentage of incomplete pathways waiting more than 18 weeks will be reported alongside the median and calculated as 100 minus the published percentage within 18 weeks. Monthly observations will be retained, and the December month-end observation will represent each calendar year in the annual series.
* **Overall inpatient care experience:** This outcome will be measured as the nationally weighted percentage of eligible adult inpatient respondents in England who rated their overall care experience 9 or 10 on the 0–10 item in the CQC Adult Inpatient Survey. 

> *Estimates will be indexed by survey year. The question identifier and wording, sampling period, valid response count, and weighting method will be recorded where available. The primary comparable series will begin in 2012.*

* **Public satisfaction with the NHS:** This outcome will be measured as the weighted percentage of BSA survey respondents aged 18 years or older and resident in England who reported being very or quite satisfied with the way the NHS runs. 

> *The denominator will include all respondents in England who selected one of the five substantive satisfaction responses. “Don’t know” responses, refusals, and missing responses will be excluded. England-specific estimates will be extracted where they match this definition or calculated from the survey micro-data using the appropriate wave-specific weights. The survey year will be recorded. The historical search will begin with the 1983 wave, and unavailable or non-comparable waves will be recorded as missing.*

* **Prescription items charged at dispensing:** The OPP indicator will be defined as the percentage of NHS prescription items dispensed in the community in England for which the patient paid the prescription charge at the point of dispensing. 

> *For each April–March financial year, the number of charged items will be divided by the sum of charged and exempt items and multiplied by 100. Counts will be extracted from Table A4 of the NHSBSA’s Prescription Cost Analysis additional tables. Items covered by a Prescription Prepayment Certificate will be included in the denominator and excluded from the numerator.*

* **Inflation-adjusted annual basic pay per FTE for NHS doctors:** Annual basic pay per FTE across consistent medical grades or bands (to avoid compositional staff-mix bias), adjusted for inflation.

> *Physician pay was measured as the mean annual basic pay per full-time equivalent post, by grade, among directly employed Hospital and Community Health Services doctors in NHS trusts and other core organisations in England. Nominal estimates were extracted from Table 2a of NHS England’s NHS Staff Earnings Estimates for each financial year from 2010/11 to 2025/26. Values were converted to 2025/26 pounds using the ratio of the mean UK all-items CPIH for April 2025 to March 2026 to the mean CPIH for the corresponding financial year.*


$$
\text{Real basic pay}_{g,t}
=
\text{Nominal mean annual basic pay per FTE}_{g,t}
\times
\frac{\text{Mean CPIH}_{2025/26}}{\text{Mean CPIH}_{t}}
$$


* **NHS workforce exit rate among doctors:** Number of doctors present in the covered NHS workforce in England at the start of the year who left by year-end, divided by the corresponding starting headcount.

> *Annual workforce exit was defined as the number of doctors recorded as leaving the active Hospital and Community Health Services workforce in NHS trusts and other core organisations in England over a 12-month period, divided by the corresponding doctor headcount at the start of that period and multiplied by 100. National headcount figures for doctors of all grades were extracted from Table 2 of NHS England’s HCHS Workforce Statistics turnover workbook for each March-to-March period from 2010/11 to 2025/26. The measure included transitions out of active service captured by NHS England, including some temporary absences.*


$$
\text{Annual exit proportion (\%)} =
100 \times
\frac{\text{Headcount of HCHS doctor leavers over the 12-month period}}
{\text{HCHS doctor headcount at the start of the period}}
$$


* **Physician job satisfaction:** Percentage of positive responses to a consistently worded job satisfaction item from the NHS Staff Survey archive starting in 2003.

> *Pay satisfaction was measured as the annual weighted percentage of respondents in the NHS Staff Survey’s national Medical & Dental occupational group in England who reported being satisfied or very satisfied with their level of pay. Estimates were extracted by survey year and reported alongside the number of valid responses. This outcome represented satisfaction with pay in the published occupational group.*

### Quality Control and Dataset Integration

Before analysis, policy records and outcome series will be audited for duplicate entries, unit consistency, calendar alignment (calendar year vs. UK financial year), and outliers.


---

## Data Analysis Plan

Data analysis will proceed in descriptive and inferential stages aligned with the study objectives and hypotheses:

### Descriptive Analysis and Trend Assessment

Categorical policy variables will be summarized using absolute frequencies and percentages with explicit denominators. 

Active duration and quantitative magnitudes will be summarized using means and standard deviations (if approximately symmetric) or medians and interquartile ranges (if skewed). 

Longitudinal trends for all seven outcomes will be described annually and visualized with time-series plots across each outcome’s available observation window.

### Longitudinal Ecological Time-Series Inference

To evaluate associations between healthcare policy changes and each population-level outcome, each outcome will be analyzed over its full available time series. 

Depending on series length and intervention density, interrupted time-series (ITS) / segmented regression and dynamic time-series regression models with autocorrelated errors (such as ARIMAX or regression with ARIMA errors / generalized least squares) will be used to estimate changes in level and slope following major policy shifts as well as associations with annual policy counts/indicators (stratified by domain, policy lever, domain-specific direction, political direction, and design magnitude).

Model assumptions including stationarity, residual autocorrelation (via Durbin–Watson tests and ACF/PACF diagnostics), and heteroskedasticity will be formally assessed. 

Where autocorrelation or heteroskedasticity is detected, Newey–West heteroskedasticity- and autocorrelation-consistent (HAC) standard errors or appropriate ARIMA error structures will be applied. 

Effect estimates (level changes, slope changes, or regression coefficients) will be reported with 95% confidence intervals.

### Confounding and Missing Data

Given the ecological design and potential concurrent macroeconomic or system-wide shocks (such as recessions or the COVID-19 pandemic), results will be interpreted strictly as population-level associations rather than definitive individual-level causal effects; however, the models will estimate temporal associations between healthcare policy changes and study outcomes without explicitly adjusting for underlying secular trends or including indicators for major external shocks.

Intermediate missing values in outcome series will not be coded as zero.

### Statistical Software

All data preparation, statistical analyses, and visualizations will be performed in Python. 

Data will be processed using `pandas`, statistical analyses will be conducted using `SciPy` and `statsmodels`, and figures will be generated using `Matplotlib` and `Seaborn`. 

Analysis scripts and software versions will be archived to support reproducibility.
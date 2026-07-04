# Australian ED Snapshot (2024–25)

End-to-end analytics portfolio: **Python ETL → long-format CSV mart → Power BI**.

From 57 AIHW tables, I selected **five** that jointly cover demand, performance, timing, demographics, and outcomes — without mixing national and state grain. A Python extraction pipeline reshapes wide, footnote-heavy Excel sheets into a consistent long format and validates row counts before reporting.

> **Story:** Emergency department demand and performance vary significantly across geography, time, and patient demographics in Australia.

## Analytical approach

### Problem framing

AIHW publishes 57 tables on emergency department care, but they differ in **grain** (national vs state), **measure** (counts, rates, ratios), and **dimension** (remoteness, hospital, time, demographics). A dashboard that loads everything would mix incompatible scopes and produce misleading comparisons.

I scoped this project to one coherent question:

> *How do ED demand, wait times, timing patterns, and visit outcomes vary across geography, time, and population — within what public 2024–25 data actually allows?*

### Why these five tables

Each table answers one analytical lens. Together they form a **minimum viable story** without hospital-level or time-series data.

| Table | Lens | Analytical role | Why not another table? |
|-------|------|-----------------|------------------------|
| **3.3** | Geography (demand) | Volume and triage mix by **patient remoteness** | Tests *where demand sits*; remoteness = residence, not hospital location |
| **5.4** | Performance (wait) | Median wait by remoteness × triage | Pairs with 3.3 to test *demand–performance gap* — volume alone is not equity |
| **4.4** | Time (operations) | Day × time-band demand pattern | Operational signal for staffing; national only, no state split in source |
| **3.1** | Demographics | Age × sex by state | Enables **state comparison** (incl. WA); national tables cannot isolate WA geography |
| **4.13** | Outcomes | Episode end status by state | Completes the patient journey — *what happened after the visit* |

**Deliberate exclusions:** Hospital-level tables, monthly trends, and MyHospitals API feeds were out of scope — they would add grain complexity without strengthening the core narrative for a single-FY snapshot.

### Hypotheses tested

| Hypothesis | Result | Analytical note |
|------------|--------|-----------------|
| ED demand is concentrated in major cities | **Supported** — 62.6% of known-remoteness presentations | Absolute volume ≠ per-capita burden; rates in 3.3 show higher presentation rates in remote areas |
| Remote patients wait much longer | **Not supported at this grain** — median wait 17–19 min nationally | Naive geography–performance story breaks down; triage mix and access patterns matter more than a single wait metric |
| Demand has strong time-of-week patterns | **Supported** — Monday peak; 10–11 am busiest slot | Actionable for workforce planning at network level |
| Outcome mix is similar across states | **Partially rejected** — departed-without-admission dominates everywhere but **% varies by state** (e.g. WA 63.8%) | State slicer enables comparative analysis 3.3/5.4/4.4 cannot provide |

### What this project demonstrates

- **Scoping:** Reduced 57 sheets → 5 tables with explicit domain mapping ([`ahs_tables.csv`](data/reference/ahs_tables.csv))
- **Data modelling:** Wide Excel → long CSV; separated measures (presentations / rate / ratio); stripped footnote rows
- **Grain literacy:** Documented national vs state scope; did not imply WA-only geography from national remoteness tables
- **BI design:** Two-page narrative (Who & Where / When & Outcome); KPI cards tied to analytical questions, not vanity metrics
- **Interpretation:** Reported findings that **contradict intuition** (similar wait times) alongside expected patterns (urban volume concentration)

## Dashboard preview

| Who & Where | When & Outcome |
|:---:|:---:|
| ![Who & Where](powerbi/who%26where.png) | ![When & Outcome](powerbi/when%26outcome.png) |

Open the report in Power BI Desktop: [`powerbi/au-ed-snapshot.pbix`](powerbi/au-ed-snapshot.pbix)

## Data transformation — wide Excel vs cleansed CSV

| Aspect | Before (raw Excel) | After (processed CSV) |
|--------|-------------------:|----------------------:|
| Tables used | 57 sheets | **5** curated tables |
| Format | Wide (columns = remoteness / state / day) | **Long** (`value` + dimension columns) |
| Footnote rows | Mixed with data | **Excluded** (non-numeric rows dropped) |
| Measure types | Count, rate, ratio in same block | **`measure` column** separates them |
| **Output files** | 1 `.xlsx` | **5 CSVs** (759 rows total) |

| Output CSV | Rows | Scope |
|------------|-----:|-------|
| `demand_by_remoteness_triage.csv` | 78 | national |
| `wait_by_remoteness_triage.csv` | 36 | national |
| `demand_by_dow_time.csv` | 312 | national |
| `demand_by_age_sex_state.csv` | 243 | states |
| `outcome_by_status_state.csv` | 90 | states |

## Key findings

| Finding | So what |
|---------|---------|
| **62.6%** of presentations (known remoteness) are from **major cities** (5.5M of 8.8M; national total 9.1M) | Absolute demand is urban-heavy; equity analysis needs **rate** (Table 3.3), not count alone |
| Median wait **17–19 min** by remoteness (national **18 min**) | Challenges "remote = worse access" at aggregate level — wait is not the main geographic differentiator |
| Peak demand: **Monday**, **10 am–11:59 am** | Network-level operational signal for rostering and surge planning |
| Most visits end **without admission**; WA **63.8%** departed | Outcome mix varies by state — national geography tables cannot surface this; state slicer required |

### Implications

- **Planning:** Volume follows urban residence; peak hours are predictable — staffing models can use national time patterns even when state outcomes differ.
- **Equity:** Geography shows up in **volume and triage mix** more clearly than in **median wait** at this aggregation — policy discussion needs rate and triage context, not wait alone.
- **Phase 2:** Hospital grain, multi-year trend, or ambulance linkage — documented as out of scope, not omitted by oversight.

## Pipeline

```
emergency-department-care-2024-25.xlsx
        ↓
extract_ahs_tables.py    # read 5 sheets, wide → long
        ↓
data/processed/*.csv     # 5 validated CSVs
        ↓
reshape_for_powerbi.py   # row-count QA
        ↓
Power BI Desktop         # Import CSV, 2-page dashboard
```

| Script | Purpose |
|--------|---------|
| `extract_ahs_tables.py` | Extract 5 AIHW tables; melt to long format; write CSVs |
| `reshape_for_powerbi.py` | Validate all processed files exist and are non-empty |

## Reproduce locally

**Requirements:** Python 3.10+, Power BI Desktop (Windows)

```bash
git clone <your-repo-url>
cd au-ed-snapshot
python3 -m pip install -r requirements.txt
```

Download [Emergency department care 2024–25](https://www.aihw.gov.au/reports-data/myhospitals/content/data-downloads) and save as:

```
data/raw/emergency-department-care-2024-25.xlsx
```

```bash
python3 src/extract_ahs_tables.py
python3 src/reshape_for_powerbi.py
```

**Power BI:** Get Data → Text/CSV → connect to `data/processed/` files. Open [`powerbi/au-ed-snapshot.pbix`](powerbi/au-ed-snapshot.pbix) or rebuild from the CSVs. Step-by-step guide: [`GETTING_STARTED.md`](GETTING_STARTED.md).

## Project structure

```
src/                  Python extraction and validation
data/
  raw/                AIHW Excel source (not in git)
  reference/          ahs_tables.csv — table mapping
  processed/          Long-format CSVs for Power BI
powerbi/              .pbix report and page screenshots
docs/
  executive_memo.md   1-page summary
GETTING_STARTED.md    Build guide (Steps 0–6)
```

## Notes

- **Single FY** (2024–25); tables 3.3, 5.4, 4.4 are **national** only — no WA-only geography in those charts.
- Remoteness = **patient usual residence**, not hospital location.
- No hospital-level or monthly grain in the selected tables.
- `data/raw/` may be omitted from git; comply with [AIHW](https://www.aihw.gov.au/) terms of use.

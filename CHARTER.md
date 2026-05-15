# Project Charter

| Field | Value |
|---|---|
| Team members | Priyanka Pasari, Yash Anand |
| Project type | predictive |
| Charter version | v2 (final) |
| Date | 2026-05-15 |
| Charter status | LOCKED |

## 1. Problem and stakeholder

India's primary capital market has grown sharply since 2015, but IPO activity fluctuates
significantly from year to year. SEBI and market analysts need to understand what macro
conditions drive listing activity. This project asks a focused, falsifiable question:

**Does India's annual GDP growth rate predict the number of mainboard IPOs listed on
NSE/BSE that year?**

The stakeholder is a policy analyst at SEBI's Department of Economic and Policy Analysis
who wants a simple, evidence-based signal for whether a given year's macro environment
is likely to produce high or low IPO activity.

## 2. Main outcome variable

- **Name:** Annual mainboard IPO count
- **Unit:** Number of listings (integer)
- **Source:** SEBI annual reports on primary market issuances, cross-referenced with
  PRIME Database published statistics
- **Population:** All mainboard IPOs listed on NSE or BSE, 2015–2024 (n = 10 annual
  observations)
- **Exclusions:** SME IPOs excluded; rights issues and FPOs excluded

## 3. Main quantitative success threshold

Pearson correlation between annual GDP growth rate and annual IPO count is |r| >= 0.30,
indicating at least a moderate positive relationship. Baseline for comparison is r = 0
(the naive mean prediction).

## 4. Baseline to beat

**Naive mean baseline:** predict every year's IPO count as the historical mean
(38.8 listings/year). This gives a baseline MAE of 18.96 listings per year.
A GDP-based model must show a meaningful improvement on this.

## 5. Falsifiable hypothesis

Years with above-median GDP growth will have a statistically higher mean IPO count than
years with below-median GDP growth (two-sample t-test, p < 0.05). The direction of
the relationship is expected to be positive: stronger growth → more listings.

## 6. Data sources

**GDP growth rate:**
- Indicator: NY.GDP.MKTP.KD.ZG (annual % growth, constant prices)
- Source: World Bank World Development Indicators
- URL: https://data.worldbank.org/indicator/NY.GDP.MKTP.KD.ZG?locations=IN
- Access: Public, no login required
- Probe: `artifacts/probes/probe_data.py`

**Mainboard IPO count:**
- Source: SEBI annual reports (primary market chapter) + PRIME Database summary statistics
- URL: https://www.sebi.gov.in/reports-and-statistics/
- Access: Public PDFs; counts manually verified for 2015–2024
- Probe: `artifacts/probes/probe_data.py`

**Combined dataset:** `data/india_gdp_ipo.csv` — 10 rows, 3 columns
(year, gdp_growth_pct, ipo_count)

## 7. Scope limits

- We do NOT claim causality — this is a correlational/predictive study only.
- We do NOT analyse sub-annual (quarterly/monthly) data.
- We do NOT model individual company or sector characteristics.
- We do NOT include SME IPOs, rights issues, or FPOs.
- We do NOT extend beyond 2024 (2025 data not yet finalised by SEBI).

## 8. Risks and fallbacks

| Risk | Fallback |
|---|---|
| n=10 gives low statistical power | Report effect size (r) alongside p-value; acknowledge limitation explicitly in report |
| GDP growth and IPO count are both trending upward post-2020 (spurious correlation risk) | Report correlation on full period AND separately on 2015–2019 pre-COVID sub-period |
| SEBI IPO counts differ slightly across sources | Use PRIME Database as tiebreaker; document any discrepancy in report |

## 9. Reproducibility checklist

- [x] `uv run main.py` runs end-to-end from repo root with no manual steps
- [x] Writes `outputs/baseline_metric.json` with real MAE value
- [x] Writes `outputs/primary_metric.json` with metric_name, value, threshold, passed
- [x] Writes `outputs/milestone_manifest.json` with charter_locked: true
- [x] Writes `outputs/figures/scatter_gdp_vs_ipo.png`
- [x] Writes `outputs/figures/timeseries_gdp_ipo.png`
- [x] `README.md` documents exact run command and all expected outputs
- [x] All data committed to `data/india_gdp_ipo.csv`

## 10. Team roles

| Member | Role |
|---|---|
| Priyanka Pasari | Data collection, data cleaning, repo management, final submission |
| Yash Anand | Research design, analysis, interpretation, report writing |

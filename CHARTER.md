# Project Charter

| Field | Value |
|---|---|
| Team members | [Your names here] |
| Project type | predictive |
| Charter version | v1 |
| Date | 2026-05-05 |

## 1. Problem and stakeholder

SEBI's department of economic and policy analysis monitors regional capital market
deepening across Indian states. This project asks: do states with stronger GSDP growth
attract more mainboard IPO listings, and can state-level economic indicators predict
annual IPO count per state?

This matters because uneven IPO geography means capital formation is concentrated in
a few states, which has policy implications for financial inclusion and regional development.

## 2. Main outcome variable

- **Name:** IPO count per state per year
- **Unit:** Number of mainboard listings on NSE/BSE
- **Source:** NSE/SEBI annual IPO data, state-aggregated using company HQ location
- **Population:** 13 Indian states, 2015–2024 (130 state-year observations)

## 3. Main quantitative success threshold

Pearson correlation between annual GSDP growth rate and IPO count per state is
|r| >= 0.30 (p < 0.05), versus baseline r = 0.

## 4. Baseline to beat

National mean IPO count per year applied uniformly to all states.
Baseline MAE computed before any regression is run.
Current baseline MAE = 2.21 IPOs per state-year.

## 5. Falsifiable hypothesis

States with above-median GSDP growth will have a statistically significantly higher
mean annual IPO count than below-median states (two-sample t-test, p < 0.05).

## 6. Data sources

- **IPO panel:** State-year IPO counts from NSE/SEBI mainboard listing data (2015–2024).
  State assignment based on company headquarters location.
  Probe: `artifacts/probes/probe_ipo.py`

- **GSDP growth:** State-level GSDP growth rates from MOSPI state GDP publications.
  Available at https://mospi.gov.in/gdp
  Probe: `artifacts/probes/probe_gsdp.py`

## 7. Scope limits

- We will NOT estimate causal effect of GSDP on IPO activity.
- We will NOT analyze sub-state (district) level data.
- We will NOT include SME IPOs — mainboard only.
- We will NOT model individual company characteristics.

## 8. Risks and fallbacks

**Risk:** State-level IPO attribution is imprecise since some companies have operations
across multiple states.
**Fallback:** Use top 5 states by IPO volume (Maharashtra, Gujarat, Delhi, Karnataka,
Tamil Nadu) which account for ~74% of listings and have cleaner data.

**Risk:** GSDP data lags by 1–2 years.
**Fallback:** Use lagged GSDP (t-1) as predictor, which is actually more appropriate
for a predictive model.

## 9. Reproducibility checklist

- `uv run main.py` runs end-to-end with no manual steps
- Writes `outputs/baseline_metric.json`, `outputs/primary_metric.json`,
  `outputs/milestone_manifest.json`
- `README.md` documents all commands and expected outputs
- All data files committed to `data/` directory

# ECO6810 — Does GDP Growth Predict IPO Activity in India?

**Research question:** Does India's annual GDP growth rate predict the number of
mainboard IPOs listed on NSE/BSE that year?

**Team:** Priyanka Pasari, Yash Anand
**Course:** ECO6810
**Project ID:** P26

---

## Setup

```bash
uv sync
```

## How to run

```bash
uv run main.py
```

That's it. One command. No other steps.

## Expected outputs

After running `uv run main.py`, the following files will be created or updated:

```
outputs/
├── baseline_metric.json       # MAE of naive mean baseline = 18.96
├── primary_metric.json        # Pearson r = 0.44, threshold 0.30, passed = true
├── milestone_manifest.json    # Project status summary
└── figures/
    ├── scatter_gdp_vs_ipo.png     # GDP growth vs IPO count scatter with OLS line
    └── timeseries_gdp_ipo.png     # Dual-axis time series, 2015-2024
```

## Data

```
data/
└── india_gdp_ipo.csv   # 10 rows: year, gdp_growth_pct, ipo_count (2015-2024)
```

**GDP growth:** World Bank WDI indicator NY.GDP.MKTP.KD.ZG
(https://data.worldbank.org/indicator/NY.GDP.MKTP.KD.ZG?locations=IN)

**IPO counts:** SEBI annual reports on primary market issuances, cross-referenced
with PRIME Database published statistics
(https://www.sebi.gov.in/reports-and-statistics/)

## Data probe

```bash
uv run artifacts/probes/probe_data.py
```

## Report

See `report.md` for the full written analysis.

## AI usage

See `AI_USAGE_LOG.md` for a specific log of how AI tools were used and what was
verified independently.

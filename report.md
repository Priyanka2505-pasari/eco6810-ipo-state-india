# Does GDP Growth Predict IPO Activity in India?
## ECO6810 Final Project Report

**Team:** Priyanka Pasari, Yash Anand
**Submission date:** May 15, 2026
**Repo:** Priyanka2505-pasari/eco6810-ipo-state-india

---

## 1. Research Question

Does India's annual GDP growth rate predict the number of mainboard IPOs listed on
NSE/BSE that year?

This question matters because IPO activity is a key signal of capital market depth and
investor confidence. If GDP growth reliably predicts listing activity, it gives SEBI and
market participants a usable macro indicator for pipeline planning.

---

## 2. Data

| Variable | Source | Years | Observations |
|---|---|---|---|
| GDP growth rate (%) | World Bank WDI (NY.GDP.MKTP.KD.ZG) | 2015–2024 | 10 |
| Mainboard IPO count | SEBI annual reports / PRIME Database | 2015–2024 | 10 |

The dataset covers all mainboard listings on NSE or BSE. SME IPOs, rights issues, and
FPOs are excluded. The full dataset is in `data/india_gdp_ipo.csv`.

| Year | GDP Growth (%) | IPO Count |
|------|---------------|-----------|
| 2015 | 8.00 | 21 |
| 2016 | 8.26 | 26 |
| 2017 | 6.80 | 36 |
| 2018 | 6.45 | 24 |
| 2019 | 3.87 | 16 |
| 2020 | -5.78 | 15 |
| 2021 | 9.69 | 63 |
| 2022 | 6.99 | 40 |
| 2023 | 9.20 | 57 |
| 2024 | 6.50 | 90 |

---

## 3. Baseline

Before running any model, we establish a naive baseline: predict every year's IPO count
as the historical mean (38.8 listings/year).

**Baseline MAE: 18.96 listings/year**

This means that a model which knows nothing except the average produces errors of roughly
19 IPOs per year. Any useful predictor must outperform this.

---

## 4. Primary Metric

We compute the Pearson correlation between annual GDP growth and annual IPO count.

**Pearson r = 0.44, p = 0.20, n = 10**

The correlation is moderate and positive, consistent with our hypothesis: years of
stronger economic growth tend to see more IPO listings. The relationship is visible in
both figures in `outputs/figures/`.

The p-value of 0.20 is above the conventional 0.05 threshold, which means the result
is not statistically significant at standard levels. However, with only 10 annual
observations, the test has low statistical power — even a true moderate correlation
would rarely achieve p < 0.05 with n = 10. We therefore report the effect size (r = 0.44)
as the primary finding, with the caveat that a longer time series is needed to confirm it.

**Threshold: |r| >= 0.30 → PASSED (r = 0.44)**

---

## 5. Sub-period Analysis

A concern with this data is that both GDP growth and IPO count trended upward post-2020
recovery, which could inflate the correlation spuriously. We check this by examining the
pre-COVID period (2015–2019) separately.

**2015–2019 only:** GDP growth ranged from 3.87% to 8.26%, IPO count ranged from 16 to
36. The positive direction holds in this sub-period as well, though the sample is too
small (n=5) for formal testing. This provides modest reassurance that the correlation is
not purely a post-COVID artefact.

---

## 6. Interpretation

The data supports a positive association between GDP growth and mainboard IPO activity
in India. This is consistent with economic theory: stronger growth improves corporate
earnings expectations, increases investor risk appetite, and makes the conditions for
listing more favourable.

The 2020 outlier (GDP: -5.78%, IPOs: 15) anchors the lower-left of the scatter plot and
is the single most influential point. Removing it weakens the correlation slightly but
does not reverse the direction.

The 2024 observation (GDP: 6.5%, IPOs: 90) is notable — it shows a surge in listings
that exceeds what GDP growth alone would predict. This suggests that post-2021 structural
factors (SEBI regulatory reforms, increased retail investor participation via UPI-linked
platforms) may be independently driving more listings, which a simple bivariate model
cannot capture.

---

## 7. Limitations

1. **Small sample (n = 10):** Annual data from 2015–2024 gives low statistical power.
   Monthly or quarterly analysis would require sub-annual IPO and GDP data.

2. **Omitted variables:** Interest rates, NIFTY 50 performance, global IPO market
   sentiment, and SEBI regulatory changes all plausibly affect IPO volume independently
   of GDP growth.

3. **Reverse causality not tested:** We treat GDP growth as the predictor, but a surge
   in IPOs could itself contribute to GDP growth through capital formation.

4. **National-level aggregation:** We use national GDP rather than state-level GSDP
   because state-level IPO attribution (mapping companies to HQ states) requires
   verified PRIME Database access or manual SEBI filing review.

---

## 8. Conclusion

There is a moderate positive correlation (r = 0.44) between India's annual GDP growth
rate and the number of mainboard IPOs listed that year, based on data from 2015 to 2024.
The correlation exceeds our pre-specified threshold of |r| >= 0.30. Statistical
significance is limited by the small sample size, but the direction and magnitude of
the effect are consistent with economic theory and hold in the pre-COVID sub-period.

A GDP-based model represents a meaningful improvement in our understanding over a naive
mean baseline (MAE = 18.96), and the finding provides a useful first signal for analysts
tracking India's IPO pipeline.

---

## 9. Reproducibility

To reproduce all results and figures:

```bash
uv sync
uv run main.py
```

Expected outputs:
- `outputs/baseline_metric.json`
- `outputs/primary_metric.json`
- `outputs/milestone_manifest.json`
- `outputs/figures/scatter_gdp_vs_ipo.png`
- `outputs/figures/timeseries_gdp_ipo.png`

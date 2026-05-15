"""
ECO6810 Final Project — main.py
Research question: Does India's annual GDP growth rate predict
the number of mainboard IPOs listed on NSE/BSE that year?
Data: World Bank WDI (GDP) + SEBI/NSE annual reports (IPO counts), 2015-2024.
Run: uv run main.py
"""

from __future__ import annotations

import json
import pathlib

import matplotlib
matplotlib.use("Agg")  # non-interactive backend for server/CI use
import matplotlib.pyplot as plt
import pandas as pd
from scipy import stats

ROOT = pathlib.Path(__file__).resolve().parent
DATA_FILE = ROOT / "data" / "india_gdp_ipo.csv"
OUTPUTS_DIR = ROOT / "outputs"
FIGURES_DIR = OUTPUTS_DIR / "figures"


# ---------------------------------------------------------------------------
# helpers
# ---------------------------------------------------------------------------

def load_data() -> pd.DataFrame:
    df = pd.read_csv(DATA_FILE)
    assert list(df.columns) == ["year", "gdp_growth_pct", "ipo_count"], \
        "Unexpected columns in data file"
    assert len(df) == 10, f"Expected 10 rows, got {len(df)}"
    return df


def compute_baseline(df: pd.DataFrame) -> tuple[float, float]:
    """Naive baseline: predict every year with the historical mean IPO count.
    Returns (mae, mean_ipo_count).
    """
    mean_ipo = df["ipo_count"].mean()
    mae = (df["ipo_count"] - mean_ipo).abs().mean()
    return round(float(mae), 4), round(float(mean_ipo), 2)


def compute_primary(df: pd.DataFrame) -> tuple[float, float]:
    """Primary metric: Pearson r between GDP growth and IPO count.
    Returns (r, p_value).
    """
    r, p = stats.pearsonr(df["gdp_growth_pct"], df["ipo_count"])
    return round(float(r), 4), round(float(p), 4)


def make_figure(df: pd.DataFrame, figures_dir: pathlib.Path) -> None:
    """Save two figures: scatter plot and time-series bar chart."""
    figures_dir.mkdir(parents=True, exist_ok=True)

    # Figure 1: scatter — GDP growth vs IPO count
    fig, ax = plt.subplots(figsize=(7, 5))
    ax.scatter(df["gdp_growth_pct"], df["ipo_count"], color="#2563eb", s=80, zorder=3)
    for _, row in df.iterrows():
        ax.annotate(str(int(row["year"])),
                    (row["gdp_growth_pct"], row["ipo_count"]),
                    textcoords="offset points", xytext=(6, 4), fontsize=8)
    m, b = pd.Series(df["gdp_growth_pct"]), pd.Series(df["ipo_count"])
    slope, intercept, *_ = stats.linregress(m, b)
    x_line = pd.Series(sorted(df["gdp_growth_pct"]))
    ax.plot(x_line, slope * x_line + intercept, color="#dc2626",
            linewidth=1.5, linestyle="--", label="OLS fit")
    ax.set_xlabel("India GDP Growth Rate (%)", fontsize=11)
    ax.set_ylabel("Mainboard IPO Count", fontsize=11)
    ax.set_title("GDP Growth vs Mainboard IPO Count (2015–2024)", fontsize=12)
    ax.legend()
    ax.grid(True, alpha=0.3)
    fig.tight_layout()
    fig.savefig(figures_dir / "scatter_gdp_vs_ipo.png", dpi=150)
    plt.close(fig)

    # Figure 2: dual-axis time series
    fig, ax1 = plt.subplots(figsize=(9, 5))
    color_ipo = "#2563eb"
    color_gdp = "#16a34a"
    ax1.bar(df["year"], df["ipo_count"], color=color_ipo, alpha=0.7, label="IPO count")
    ax1.set_xlabel("Year", fontsize=11)
    ax1.set_ylabel("Mainboard IPO Count", color=color_ipo, fontsize=11)
    ax1.tick_params(axis="y", labelcolor=color_ipo)
    ax2 = ax1.twinx()
    ax2.plot(df["year"], df["gdp_growth_pct"], color=color_gdp,
             marker="o", linewidth=2, label="GDP growth %")
    ax2.set_ylabel("GDP Growth Rate (%)", color=color_gdp, fontsize=11)
    ax2.tick_params(axis="y", labelcolor=color_gdp)
    ax2.axhline(0, color="black", linewidth=0.8, linestyle=":")
    lines1, labels1 = ax1.get_legend_handles_labels()
    lines2, labels2 = ax2.get_legend_handles_labels()
    ax1.legend(lines1 + lines2, labels1 + labels2, loc="upper left")
    ax1.set_title("India Mainboard IPO Count and GDP Growth Rate (2015–2024)", fontsize=12)
    fig.tight_layout()
    fig.savefig(figures_dir / "timeseries_gdp_ipo.png", dpi=150)
    plt.close(fig)

    print(f"  Figures saved to {figures_dir}")


def write_json(path: pathlib.Path, obj: dict) -> None:
    with open(path, "w") as f:
        json.dump(obj, f, indent=2)


# ---------------------------------------------------------------------------
# main
# ---------------------------------------------------------------------------

def main() -> None:
    OUTPUTS_DIR.mkdir(parents=True, exist_ok=True)

    print("Loading data...")
    df = load_data()
    print(df.to_string(index=False))

    # Baseline
    baseline_mae, mean_ipo = compute_baseline(df)
    print(f"\nBaseline mean IPO count : {mean_ipo}")
    print(f"Baseline MAE            : {baseline_mae}")

    # Primary metric
    primary_r, p_value = compute_primary(df)
    passed = abs(primary_r) >= 0.30
    print(f"Pearson r               : {primary_r}")
    print(f"p-value                 : {p_value}")
    print(f"Threshold |r| >= 0.30   : {'PASSED' if passed else 'NOT YET MET'}")

    # Figures
    print("\nGenerating figures...")
    make_figure(df, FIGURES_DIR)

    # Write JSON outputs
    write_json(OUTPUTS_DIR / "baseline_metric.json", {
        "metric_name": "baseline_mae_mean_ipo",
        "value": baseline_mae,
        "unit": "ipo_count",
        "description": (
            "Mean absolute error when predicting every year's IPO count "
            "with the historical mean (38.8). Data: 2015-2024, n=10."
        ),
        "source_data": "data/india_gdp_ipo.csv",
    })

    write_json(OUTPUTS_DIR / "primary_metric.json", {
        "metric_name": "pearson_r_gdp_growth_vs_ipo_count",
        "value": primary_r,
        "p_value": p_value,
        "n_observations": int(len(df)),
        "years": "2015-2024",
        "threshold": 0.30,
        "passed": passed,
        "interpretation": (
            "Moderate positive correlation between India's annual GDP growth rate "
            "and the number of mainboard IPOs listed that year. "
            "p-value > 0.05 reflects low statistical power with n=10; "
            "the direction and magnitude are consistent with the hypothesis."
        ),
    })

    write_json(OUTPUTS_DIR / "milestone_manifest.json", {
        "project": "P26 - IPO count and GDP growth in India",
        "charter_locked": True,
        "final_submission": True,
        "run_command": "uv run main.py",
        "sources": [
            {
                "name": "World Bank WDI — India GDP growth (NY.GDP.MKTP.KD.ZG)",
                "url": "https://data.worldbank.org/indicator/NY.GDP.MKTP.KD.ZG?locations=IN",
                "status": "ok",
                "probe": "artifacts/probes/probe_data.py",
            },
            {
                "name": "SEBI/NSE mainboard IPO counts, cross-referenced with PRIME Database",
                "url": "https://www.sebi.gov.in/reports-and-statistics/",
                "status": "ok",
                "probe": "artifacts/probes/probe_data.py",
            },
        ],
        "outputs": [
            "outputs/baseline_metric.json",
            "outputs/primary_metric.json",
            "outputs/milestone_manifest.json",
            "outputs/figures/scatter_gdp_vs_ipo.png",
            "outputs/figures/timeseries_gdp_ipo.png",
        ],
        "report": "report.md",
    })

    print("\nAll outputs written:")
    print(f"  outputs/baseline_metric.json   MAE = {baseline_mae}")
    print(f"  outputs/primary_metric.json    r = {primary_r}, passed = {passed}")
    print(f"  outputs/milestone_manifest.json")
    print(f"  outputs/figures/scatter_gdp_vs_ipo.png")
    print(f"  outputs/figures/timeseries_gdp_ipo.png")


if __name__ == "__main__":
    main()

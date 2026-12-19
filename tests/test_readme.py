"""Tests for README.md and README_FR.md.

Run:  pytest

The READMEs are written by hand, so these tests make sure (1) the headline
numbers still match the processed data, in both languages, and (2) every
local link and image path points to a file that exists.
"""

import json
import re
from pathlib import Path

import pandas as pd
import pytest

PROJECT_ROOT = Path(__file__).resolve().parent.parent
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"
READMES = ["README.md", "README_FR.md"]


def read(name: str) -> str:
    return (PROJECT_ROOT / name).read_text(encoding="utf-8")


def english_money(value: float) -> str:
    return f"${value:,.2f}"  # $1,093.22


NBSP = " "  # non-breaking space: Canadian French typography (OQLF)


def french_money(value: float) -> str:
    # 1 093,22 $ with non-breaking spaces, so the number never splits across two lines
    return f"{value:,.2f}".replace(",", NBSP).replace(".", ",") + NBSP + "$"


def weighted(rows: pd.DataFrame, weight: str) -> float:
    rows = rows.dropna(subset=["price"])
    return (rows["price"] * rows[weight]).sum() / rows[weight].sum()


@pytest.fixture(scope="module")
def headline_prices() -> list[float]:
    """Key prices quoted in both READMEs, recomputed from the processed data."""
    lt2 = pd.read_csv(PROCESSED_DIR / "ieso_lt2_projects.csv")
    earlier = pd.read_csv(PROCESSED_DIR / "ieso_lt1_elt1_projects.csv")
    annual = pd.read_csv(PROCESSED_DIR / "aeso_pool_price_annual.csv")
    final = lt2[(lt2["procurement"] == "LT2e-1") & (lt2["listing_status"] == "In final table")]
    capacity = lt2[lt2["procurement"] == "LT2c-1"]
    storage = earlier[earlier["technology"] == "Battery Storage"]
    return [
        weighted(final, "expected_annual_production_mwh"),  # 88.84
        weighted(capacity, "contract_capacity_mw"),  # 563.48
        weighted(storage[storage["procurement"] == "E-LT1"], "contract_capacity_mw"),  # 881.09
        weighted(storage[storage["procurement"] == "LT1"], "contract_capacity_mw"),  # 672.32
        *annual["avg_price_cad_mwh"].tolist(),  # 133.63, 62.78, 43.68, 33.84
    ]


def test_english_readme_prices_match_data(headline_prices):
    text = read("README.md")
    for price in headline_prices:
        assert english_money(price) in text, english_money(price)


def test_french_readme_prices_match_data(headline_prices):
    text = read("README_FR.md")
    for price in headline_prices:
        assert french_money(price) in text, french_money(price)


def test_hour_counts_match_data():
    annual = pd.read_csv(PROCESSED_DIR / "aeso_pool_price_annual.csv")
    for name in READMES:
        text = read(name)
        for column in ["hours_at_or_below_0", "hours_above_500"]:
            for value in annual[column]:
                assert re.search(rf"\b{value}\b", text), (name, column, value)


# --- The findings (scripts/03b_analyze_market.py) ------------------------------------------------
def analysis(name: str) -> pd.DataFrame:
    return pd.read_csv(PROCESSED_DIR / "analysis" / f"{name}.csv")


@pytest.fixture(scope="module")
def finding_numbers() -> dict[str, list[str]]:
    """Every number of the findings and analysis tables, as English text, recomputed."""
    path = PROCESSED_DIR / "analysis" / "key_findings.json"
    f = json.loads(path.read_text(encoding="utf-8"))["facts"]
    spread = analysis("aeso_battery_spread")
    spread = spread[spread["months"] == "same months"]
    shape = analysis("aeso_price_shape").query("months == 'all months'")
    midday = analysis("aeso_midday_discount")
    runs = analysis("aeso_zero_price_runs").query("months == 'all months'")
    profile = analysis("ieso_round_profile")
    left_out = analysis("ieso_leave_one_out").set_index("project_left_out")
    names = analysis("ieso_developers").groupby("developer")["contract_mw"].sum()
    money_2 = [
        *(f[k] for k in ("same_demand_first", "same_demand_last", "lowest_bid_price")),
        f["closest_month_price"],
        *(f[k] for k in ("lt2e_avg_without_lowest", "lt2e_median_price", "solar_large_price")),
        *(f[k] for k in ("solar_large_without_lowest", "solar_small_price")),
        *(f[k] for k in ("storage_large_price_elt1", "storage_large_price_lt1")),
        left_out.loc["Northern Breeze Wind Project", "avg_price_without_it"],
    ]
    money_0 = [
        *spread["avg_spread_4h"],
        *spread["avg_spread_8h"],
        f["lt2c_per_calendar_day_max"],
        shape["evening_premium"].iloc[0],
        shape["evening_premium"].iloc[-1],
    ]
    percent_0 = [
        -f["spread_change"],
        -f["same_demand_change"],
        1 - f["midday_to_avg_last"],
        -f["storage_large_change"],
        f["top_1pct_share_first"],
        f["top_1pct_share_last"],
        *spread["top_10pct_days_share_4h"],
        *spread["quiet_days_share_4h"],
        *runs["share_in_long_blocks"],
        *runs["share_of_days_with_a_0_hour"],
        *profile["partnered_share_of_mw"],
        *profile["northern_share_of_mw"],
        *profile["gas_share_of_mw"],
    ]
    return {
        "money": [f"${v:,.2f}" for v in money_2] + [f"${v:,.0f}" for v in money_0],
        "percent": [f"{v:.0%}" for v in percent_0]
        + [f"{v:.1%}" for v in midday["midday_share_at_0"]],
        "ratio": [f"{v:.2f}" for v in midday["midday_to_avg"]],
        "unit": [
            f"{f['gap_gwh']:.0f} GWh",
            f"{f['gap_as_solar_mw']:.0f} MW",
            f"{f['gap_as_wind_mw']:.0f} MW",
            f"{names['Neoen']:.0f} MW",
        ],
    }


def test_english_readme_findings_match_analysis(finding_numbers):
    text = read("README.md")
    for numbers in finding_numbers.values():
        for number in numbers:
            assert number in text, number


def test_french_readme_findings_match_analysis(finding_numbers):
    text = read("README_FR.md")
    for kind, numbers in finding_numbers.items():
        for number in numbers:
            french = number.replace(",", NBSP).replace(".", ",").replace(" ", NBSP)
            if kind == "money":
                french = french.removeprefix("$") + f"{NBSP}$"  # $1,246 -> 1 246 $
            if kind == "percent":
                french = french.replace("%", f"{NBSP}%")
            assert french in text, french


def test_same_demand_price_is_lower_at_every_level():
    """Both READMEs say so."""
    table = analysis("aeso_same_demand").query("compared")
    assert (table["avg_price_2026"] < table["avg_price_2023"]).all()


@pytest.mark.parametrize("name", READMES)
def test_local_links_exist(name):
    """[text](path) and ![alt](path): every local path must exist."""
    targets = re.findall(r"\]\(([^)]+)\)", read(name))
    local = [t for t in targets if not t.startswith(("http://", "https://", "#"))]
    assert local, "no local links found"
    for target in local:
        assert (PROJECT_ROOT / target).exists(), target

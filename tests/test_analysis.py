"""Tests for the analysis (scripts/03b_analyze_market.py) and the validation gate (03a).

Run:  pytest tests/test_analysis.py

The key numbers are calculated again here in another way (SQL, in DuckDB), so a mistake in
the script cannot hide in its own test. Other tests check that the conclusions do not
depend on the choices in config.toml, and that the safety checks really stop the pipeline.
"""

import importlib.util
import json
import re
from pathlib import Path

import duckdb
import pandas as pd
import pdfplumber
import pytest

PROJECT_ROOT = Path(__file__).resolve().parent.parent
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"
ANALYSIS_DIR = PROCESSED_DIR / "analysis"


def load_script(file_name: str):
    """Import a script whose file name starts with a digit."""
    path = PROJECT_ROOT / "scripts" / file_name
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.fixture(scope="module")
def analysis():
    return load_script("03b_analyze_market.py")


@pytest.fixture(scope="module")
def validation():
    return load_script("03a_validate_data.py")


@pytest.fixture(scope="module")
def saved() -> dict:
    return json.loads((ANALYSIS_DIR / "key_findings.json").read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def facts(saved) -> dict:
    return saved["facts"]


def test_contract_facts_are_in_the_ieso_overview():
    """The two facts quoted about LT2 contracts, checked against IESO's own document."""
    path = PROJECT_ROOT / "data" / "raw" / "ieso" / "LT2-W1-results-overview.pdf"
    with pdfplumber.open(path) as pdf:
        assert "Contract terms are 20 years" in pdf.pages[2].extract_text()
        assert "May 2030: Projects expected to come into service" in pdf.pages[10].extract_text()


@pytest.fixture(scope="module")
def sql():
    """The processed CSV files as DuckDB tables: h (hours) and p (projects)."""
    con = duckdb.connect()
    con.execute(
        f"""CREATE TABLE h AS SELECT
            CAST(SUBSTR(datetime, 1, 4) AS INTEGER) AS year,
            CAST(SUBSTR(datetime, 6, 2) AS INTEGER) AS month,
            CAST(SUBSTR(datetime, 12, 2) AS INTEGER) AS hour,
            SUBSTR(datetime, 1, 10) AS day, datetime_utc,
            pool_price_cad_mwh AS price, ail_demand_mw AS demand
        FROM read_csv('{(PROCESSED_DIR / "aeso_pool_price_hourly.csv").as_posix()}',
            types={{'datetime': 'VARCHAR', 'datetime_utc': 'VARCHAR',
                    'hour_ending_label': 'VARCHAR'}})"""
    )
    files = [(PROCESSED_DIR / f"ieso_{n}_projects.csv").as_posix() for n in ("lt2", "lt1_elt1")]
    con.execute(f"CREATE TABLE p AS SELECT * FROM read_csv({files}, union_by_name=true)")
    yield lambda query: con.execute(query).fetchall()
    con.close()


# --- The committed files are up to date -------------------------------------------------
def test_committed_analysis_matches_a_rebuild(analysis, tmp_path):
    analysis.main(tmp_path)
    rebuilt = sorted(path.name for path in tmp_path.iterdir())
    assert rebuilt == sorted(path.name for path in ANALYSIS_DIR.iterdir())
    for name in rebuilt:
        same = (tmp_path / name).read_bytes() == (ANALYSIS_DIR / name).read_bytes()
        assert same, f"{name}: run python scripts/03b_analyze_market.py"


# --- The numbers, calculated again in SQL -----------------------------------------------
def test_battery_spread(sql, facts):
    """Four dearest minus four cheapest hours of each day, January to November."""
    rows = sql(
        """WITH ranked AS (
            SELECT year, day, price,
                ROW_NUMBER() OVER (PARTITION BY day ORDER BY price DESC, datetime_utc) AS dearest,
                ROW_NUMBER() OVER (PARTITION BY day ORDER BY price, datetime_utc) AS cheapest
            FROM h WHERE month <= 11),
        days AS (
            SELECT year, day, SUM(price) FILTER (dearest <= 4) - SUM(price) FILTER (cheapest <= 4)
                AS spread FROM ranked GROUP BY year, day)
        SELECT year, AVG(spread) FROM days GROUP BY year"""
    )
    spread = dict(rows)
    assert facts["spread_first"] == pytest.approx(spread[2023], abs=0.001)
    assert facts["spread_last"] == pytest.approx(spread[2026], abs=0.001)
    assert facts["spread_change"] == pytest.approx(spread[2026] / spread[2023] - 1, abs=1e-4)


def test_same_demand_prices(sql, facts):
    """2023 and 2026 prices at 2023's mix of demand levels (250 MW steps, both >= 24 hours)."""
    first, last = sql(
        """WITH steps AS (
            SELECT FLOOR(demand / 250) AS step,
                COUNT(*) FILTER (year = 2023) AS n1, COUNT(*) FILTER (year = 2026) AS n2,
                AVG(price) FILTER (year = 2023) AS p1, AVG(price) FILTER (year = 2026) AS p2
            FROM h WHERE month <= 11 GROUP BY step)
        SELECT SUM(p1 * n1) / SUM(n1), SUM(p2 * n1) / SUM(n1)
        FROM steps WHERE n1 >= 24 AND n2 >= 24"""
    )[0]
    assert facts["same_demand_first"] == pytest.approx(first, abs=0.001)
    assert facts["same_demand_last"] == pytest.approx(last, abs=0.001)


def test_midday_discount_and_crossover(sql, facts):
    midday = dict(
        sql(
            """SELECT year, AVG(price) FILTER (hour BETWEEN 10 AND 15) / AVG(price)
            FROM h WHERE month BETWEEN 4 AND 9 GROUP BY year"""
        )
    )
    assert facts["midday_to_avg_first"] == pytest.approx(midday[2023], abs=1e-4)
    assert facts["midday_to_avg_last"] == pytest.approx(midday[2026], abs=1e-4)
    # 88.84 = the LT2e-1 average price IESO publishes
    above = dict(
        sql("SELECT year, AVG(CASE WHEN price > 88.84 THEN 1.0 ELSE 0 END) FROM h GROUP BY year")
    )
    assert facts["above_lt2e_first"] == pytest.approx(above[2023], abs=1e-3)
    assert facts["above_lt2e_last"] == pytest.approx(above[2026], abs=1e-3)


def test_zero_price_blocks(sql, facts):
    """Consecutive $0 hours get the same (hour number - rank among $0 hours)."""
    longest, share = sql(
        """WITH numbered AS (
            SELECT price, ROW_NUMBER() OVER (ORDER BY datetime_utc) AS n FROM h WHERE year = 2026),
        blocks AS (
            SELECT COUNT(*) AS hours FROM (
                SELECT n - ROW_NUMBER() OVER (ORDER BY n) AS block FROM numbered WHERE price <= 0)
            GROUP BY block)
        SELECT MAX(hours), SUM(hours) FILTER (hours >= 6) / SUM(hours) FROM blocks"""
    )[0]
    assert facts["longest_block_last"] == longest == 34
    assert facts["long_blocks_last"] == pytest.approx(share, abs=1e-4)


def test_ontario_numbers(sql, facts):
    without_lowest = sql(
        """SELECT SUM(price * expected_annual_production_mwh) / SUM(expected_annual_production_mwh)
        FROM p WHERE procurement = 'LT2e-1' AND price > (SELECT MIN(price) FROM p
            WHERE procurement = 'LT2e-1') """
    )[0][0]
    assert facts["lt2e_avg_without_lowest"] == pytest.approx(without_lowest, abs=0.001)
    assert round(facts["lt2e_avg_price"], 2) == 88.84  # published by IESO
    assert round(facts["storage_change"], 2) == -0.36  # IESO: 36% below E-LT1
    large = dict(
        sql(
            """SELECT procurement, SUM(price * contract_capacity_mw) / SUM(contract_capacity_mw)
            FROM p WHERE technology = 'Battery Storage' AND contract_capacity_mw >= 100
            GROUP BY procurement"""
        )
    )
    assert facts["storage_large_price_elt1"] == pytest.approx(large["E-LT1"], abs=0.001)
    assert facts["storage_large_price_lt1"] == pytest.approx(large["LT1"], abs=0.001)
    partnered = dict(
        sql(
            """SELECT procurement, SUM(contract_capacity_mw) FILTER
                (indigenous_participation_pct >= 50) / SUM(contract_capacity_mw)
            FROM p GROUP BY procurement"""
        )
    )
    assert facts["partnered_mw_elt1"] == pytest.approx(partnered["E-LT1"], abs=1e-4)
    assert facts["partnered_mw_lt1"] == pytest.approx(partnered["LT1"], abs=1e-4)
    assert partnered["LT2e-1"] == partnered["LT2c-1"] == facts["partnered_mw_lt2"] == 1
    # IESO says the energy target was missed by about 628 GWh
    assert round(facts["gap_gwh"]) == 628


# --- The conclusions do not depend on the choices in config.toml --------------------------
@pytest.mark.parametrize(
    "midday, months", [([9, 16], [4, 9]), ([11, 14], [4, 9]), ([10, 15], [5, 8])]
)
def test_midday_discount_holds_for_other_windows(analysis, monkeypatch, midday, months):
    monkeypatch.setitem(analysis.CHOICES, "midday_hours", midday)
    monkeypatch.setitem(analysis.CHOICES, "midday_months", months)
    ratio = analysis.midday_discount(analysis.load_hourly())["midday_to_avg"]
    assert ratio.iloc[0] > 1 and ratio.iloc[-1] < 0.7


@pytest.mark.parametrize("step", [100, 500])
def test_same_demand_holds_for_other_steps(analysis, monkeypatch, step):
    monkeypatch.setitem(analysis.CHOICES, "demand_step_mw", step)
    table = analysis.same_demand(analysis.load_hourly())
    first, last, _ = analysis.same_demand_averages(table, 2023, 2026)
    assert last / first - 1 == pytest.approx(-0.83, abs=0.01)


def test_battery_spread_fell_for_both_durations(facts):
    assert facts["spread_last"] / facts["spread_first"] < 0.3
    assert facts["spread_8h_last"] / facts["spread_8h_first"] < 0.3


# --- The findings text --------------------------------------------------------------------
def test_every_finding_is_complete(saved):
    ids = [finding["id"] for finding in saved["findings"]]
    assert ids == ["crossover", "battery", "same_demand", "midday", "one_bid", "partnership"]
    for finding in saved["findings"]:
        for part in ["market", "insight", "evidence", "so_what", "limit"]:
            assert finding[part].endswith(".") or part == "market", (finding["id"], part)
        assert re.search(r"\d", finding["evidence"]), "evidence must contain a number"


def test_midday_finding_says_it_is_a_stand_in(saved):
    """No generation data in this project: a capture price must never be claimed."""
    midday = next(f for f in saved["findings"] if f["id"] == "midday")
    assert "stand in for solar output" in midday["limit"]
    assert "capture price" not in midday["insight"] + midday["evidence"] + midday["so_what"]


def test_claim_stops_the_pipeline(analysis):
    analysis.claim(True, "fine")
    with pytest.raises(ValueError, match="no longer supports"):
        analysis.claim(False, "wrong")


# --- The validation gate ------------------------------------------------------------------
@pytest.fixture()
def hourly() -> pd.DataFrame:
    path = PROCESSED_DIR / "aeso_pool_price_hourly.csv"
    return pd.read_csv(path, dtype={"hour_ending_label": str}).head(500)


def failed(checks) -> list[str]:
    return [name for name, passed, _ in checks if not passed]


def test_validation_passes_on_the_real_data():
    report = (PROCESSED_DIR / "VALIDATION_REPORT.md").read_text(encoding="utf-8")
    assert "all passed" in report and "FAIL" not in report


def test_validation_catches_bad_hours(validation, hourly):
    assert failed(validation.check_aeso(hourly)) == []
    missing_hour = hourly.drop(index=100)
    assert failed(validation.check_aeso(missing_hour)) == ["AESO: no gap in the timeline"]
    repeated = pd.concat([hourly.head(1), hourly])
    assert "AESO: no duplicate hours" in failed(validation.check_aeso(repeated))
    no_price = hourly.assign(
        pool_price_cad_mwh=hourly["pool_price_cad_mwh"].where(hourly.index > 0)
    )
    assert failed(validation.check_aeso(no_price)) == ["AESO: hours without a price"]
    demand_in_gw = hourly.assign(ail_demand_mw=hourly["ail_demand_mw"] / 1000)
    assert len(failed(validation.check_aeso(demand_in_gw))) == 1


def test_validation_catches_mixed_units(validation, analysis):
    projects = analysis.load_projects()
    assert failed(validation.check_ieso(projects)) == []
    swapped = projects.assign(price_unit="$/MWh")  # capacity prices labelled as energy prices
    assert any("$/MWh prices" in name for name in failed(validation.check_ieso(swapped)))
    gwh = projects.assign(
        expected_annual_production_mwh=projects["expected_annual_production_mwh"] / 1000
    )
    assert any("full capacity" in name for name in failed(validation.check_ieso(gwh)))

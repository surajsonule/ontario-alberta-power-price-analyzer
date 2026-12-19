"""Check the cleaned data before anything is built from it. Stops the rebuild if a check fails.

Run:  python scripts/03a_validate_data.py   (after scripts 01-03)

Input   data/processed/*.csv, and the limits in config.toml
Output  data/processed/VALIDATION_REPORT.md (one line per check); exit code 1 if any fails

Why a separate step, when pytest also checks the data? run_all.py builds the Excel file,
the charts and the public dashboard. Without this gate, a bad download would reach all of
them before anyone ran the tests.
"""

import sys
import tomllib
from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"
REPORT_PATH = PROCESSED_DIR / "VALIDATION_REPORT.md"
LIMITS = tomllib.loads((PROJECT_ROOT / "config.toml").read_text(encoding="utf-8"))["validation"]

HOURS_PER_YEAR = 8760
ONE_HOUR = pd.Timedelta(hours=1)

# One check = (name, passed?, what was found)
Check = tuple[str, bool, str]


def check_aeso(hourly: pd.DataFrame) -> list[Check]:
    """Hourly Alberta prices: complete timeline, no duplicates, plausible values."""
    time = pd.to_datetime(hourly["datetime_utc"], utc=True)
    price, demand = hourly["pool_price_cad_mwh"], hourly["ail_demand_mw"]
    duplicates = int(time.duplicated().sum())
    gaps = int((time.diff().dropna() != ONE_HOUR).sum())
    missing = int(price.isna().sum())
    floor, cap = LIMITS["price_floor"], LIMITS["price_cap"]
    low, high = LIMITS["demand_range_mw"]
    return [
        ("AESO: no duplicate hours", duplicates == 0, f"{duplicates} in {len(hourly):,} hours"),
        ("AESO: no gap in the timeline", gaps == 0, f"{gaps} steps that are not 1 hour"),
        (
            "AESO: hours without a price",
            missing <= LIMITS["max_missing_hours"],
            f"{missing} (allowed: {LIMITS['max_missing_hours']})",
        ),
        (
            f"AESO: prices between ${floor} and ${cap:,}/MWh",
            bool(price.dropna().between(floor, cap).all()),
            f"${price.min():,.2f} to ${price.max():,.2f}",
        ),
        (
            f"AESO: demand between {low:,} and {high:,} MW",
            bool(demand.between(low, high).all()),
            f"{demand.min():,.0f} to {demand.max():,.0f} MW",
        ),
    ]


def check_ieso(projects: pd.DataFrame) -> list[Check]:
    """IESO projects: no duplicates, and prices, MW and MWh in the units we expect."""
    duplicates = int(projects.duplicated(["procurement", "project_name"]).sum())
    mw = projects["contract_capacity_mw"]
    checks = [
        ("IESO: no duplicate projects", duplicates == 0, f"{duplicates} in {len(projects)}"),
        (
            "IESO: every project has a capacity",
            bool((mw > 0).all()),
            f"{mw.min()} to {mw.max()} MW",
        ),
    ]
    for unit, key in [
        ("$/MWh", "energy_price_range"),
        ("$/MW-business day", "capacity_price_range"),
    ]:
        low, high = LIMITS[key]
        price = projects.loc[projects["price_unit"] == unit, "price"].dropna()
        checks.append(
            (
                f"IESO: {unit} prices between ${low:,} and ${high:,}",
                bool(price.between(low, high).all()),
                f"${price.min():,.2f} to ${price.max():,.2f}",
            )
        )
    # Expected MWh / (MW x 8,760 hours): a wrong unit (GWh, kW) gives an impossible value
    low, high = LIMITS["capacity_factor_range"]
    factor = (projects["expected_annual_production_mwh"] / (mw * HOURS_PER_YEAR)).dropna()
    checks.append(
        (
            f"IESO: expected output between {low:.0%} and {high:.0%} of full capacity",
            bool(factor.between(low, high).all()),
            f"{factor.min():.1%} to {factor.max():.1%}",
        )
    )
    return checks


def check_published_totals(projects: pd.DataFrame, reported: pd.DataFrame) -> list[Check]:
    """Our project rows must add up to the totals IESO prints under its own tables."""
    final = projects[projects["price"].notna()]
    # (table, start of the printed label, column with the total, our rows)
    totals = [
        ("lt2e1_2026-04-09", "Total Contract Capacity", "value_1", projects, "LT2e-1"),
        ("lt2e1_2026-05-08", "Total Contract Capacity", "value_1", final, "LT2e-1"),
        ("lt2c1_2026-07-02", "Total Contract Capacity", "value_1", final, "LT2c-1"),
        ("lt1_2026-04-17", "Storage Category Total MW", "value_2", final, "LT1"),
        ("elt1_2023-09-18", "Storage Total", "value_2", final, "E-LT1"),
    ]
    checks = []
    for table, label, column, rows, procurement in totals:
        printed = reported[
            (reported["source_table"] == table) & reported["label"].str.startswith(label)
        ]
        published = float(str(printed[column].item()).replace(",", ""))
        ours = rows[rows["procurement"] == procurement]
        if label.startswith("Storage"):
            ours = ours[ours["technology"] == "Battery Storage"]
        total = ours["contract_capacity_mw"].sum()
        checks.append(
            (
                f"IESO: {procurement} MW = total printed in {table}",
                abs(total - published) <= LIMITS["total_tolerance"],
                f"{total:,.2f} vs {published:,.2f} MW",
            )
        )
    return checks


def write_report(checks: list[Check], path: Path) -> None:
    failed = sum(not passed for _, passed, _ in checks)
    result = "all passed" if failed == 0 else f"{failed} FAILED"
    lines = [
        "# Validation report",
        "",
        "Written by `scripts/03a_validate_data.py` on every rebuild. Limits: `config.toml`.",
        "If a check fails, the rebuild stops and no output is updated.",
        "",
        f"**{len(checks)} checks, {result}.**",
        "",
        "| Check | Result | Found |",
        "|---|---|---|",
        *[f"| {name} | {'pass' if ok else '**FAIL**'} | {found} |" for name, ok, found in checks],
    ]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")


def main() -> int:
    hourly = pd.read_csv(
        PROCESSED_DIR / "aeso_pool_price_hourly.csv", dtype={"hour_ending_label": str}
    )
    projects = pd.concat(
        [
            pd.read_csv(PROCESSED_DIR / "ieso_lt1_elt1_projects.csv"),
            pd.read_csv(PROCESSED_DIR / "ieso_lt2_projects.csv"),
        ],
        ignore_index=True,
    )
    reported = pd.read_csv(PROCESSED_DIR / "extracted" / "reported_totals.csv")
    checks = [
        *check_aeso(hourly),
        *check_ieso(projects),
        *check_published_totals(projects, reported),
    ]
    write_report(checks, REPORT_PATH)
    for name, passed, found in checks:
        print(f"  {'pass' if passed else 'FAIL'}  {name}: {found}")
    failed = [name for name, passed, _ in checks if not passed]
    print(f"{len(checks) - len(failed)} of {len(checks)} checks passed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())

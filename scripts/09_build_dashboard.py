"""Build the interactive dashboard: one web page that anyone can open with a link.

Run (from the project root, with the .venv active):
    python scripts/09_build_dashboard.py

Input   data/processed/*.csv           (made by scripts 02 and 03)
        data/processed/analysis/       (made by script 03b: findings and analysis tables)
Template scripts/dashboard_template.html (layout, styles and JavaScript)
Output  docs/index.html                 (published by GitHub Pages from the docs/ folder)

How it works
------------
The page carries its own data: small summary tables, written into the page as JSON
(the 47 projects, monthly and hour-of-day averages, yearly counts and the analysis tables),
instead of all 34,319 hourly prices, so it stays light and loads quickly. The charts
are drawn in the visitor's browser by plotly.js, loaded from the plotly CDN. When a
visitor changes a filter, a short JavaScript function picks the matching rows and
redraws the chart. There is no server: the page works from any static host.

Every number in the text (findings, "Data as of" date) is calculated from the data.
"""

import html
import json
import tomllib
from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"
OUTPUT_PATH = PROJECT_ROOT / "docs" / "index.html"
# The page layout, styles and JavaScript; the __NAME__ tokens are filled in below
TEMPLATE_PATH = Path(__file__).resolve().parent / "dashboard_template.html"

REPO_URL = "https://github.com/surajsonule/ontario-alberta-power-price-analyzer"
FRENCH_README_URL = f"{REPO_URL}/blob/main/README_FR.md"
# Same plotly.js version as the HTML charts (plotly 7.2.0), pinned with its hash
PLOTLY_JS = (
    '<script src="https://cdn.plot.ly/plotly-4.1.1.min.js" '
    'integrity="sha256-O24V1F27f8pb0glCkelh3cVHLNiHAJ5gCaVtq2aNch8=" '
    'crossorigin="anonymous"></script>'
)

# Same colours as the PNG and HTML charts (scripts/05_build_charts.py)
TECH_COLOURS = {
    "Solar": "#257de0",
    "Wind": "#f47230",
    "Battery Storage": "#00b894",
    "Gas": "#f2a600",  # categorical slot 4 (yellow): only in E-LT1 and LT1
    "Other": "#8c8c8c",  # neutral grey: one LT1 biogas project
}
YEAR_COLOURS = {2023: "#84b9f3", 2024: "#338ced", 2025: "#1b64be", 2026: "#0e3d7e"}
SERIES_COLOURS = {"at_0": "#257de0", "above_500": "#f47230"}
PROCUREMENT_ORDER = ["E-LT1", "LT1", "LT2e-1", "LT2c-1"]
PROCUREMENT_NAMES = {
    "E-LT1": "E-LT1 (2023, capacity)",
    "LT1": "LT1 (capacity)",
    "LT2e-1": "LT2e-1 (2026, energy)",
    "LT2c-1": "LT2c-1 (2026, capacity)",
}
# The analysis choices (evening hours, midday hours...), shared with script 03b
CHOICES = tomllib.loads((PROJECT_ROOT / "config.toml").read_text(encoding="utf-8"))["analysis"]
EVENING_HOURS = CHOICES["evening_hours"]  # 17 to 20: hours beginning 17:00 to 20:00


# ---------------------------------------------------------------------------
# 1. Summary tables (the data written into the page)
# ---------------------------------------------------------------------------
def load_projects() -> pd.DataFrame:
    projects = pd.concat(
        [
            pd.read_csv(PROCESSED_DIR / "ieso_lt1_elt1_projects.csv"),
            pd.read_csv(PROCESSED_DIR / "ieso_lt2_projects.csv"),
        ]
    )
    # The weight IESO uses for its averages: expected MWh for energy, contract MW for capacity
    energy = projects["price_unit"] == "$/MWh"
    projects["weight"] = projects["contract_capacity_mw"].where(
        ~energy, projects["expected_annual_production_mwh"]
    )
    order = {name: i for i, name in enumerate(PROCUREMENT_ORDER)}
    return projects.sort_values(
        ["procurement", "project_name"],
        key=lambda s: s.map(order) if s.name == "procurement" else s,
    )


def read_analysis(name: str) -> pd.DataFrame:
    return pd.read_csv(PROCESSED_DIR / "analysis" / f"{name}.csv")


def read_findings() -> dict:
    path = PROCESSED_DIR / "analysis" / "key_findings.json"
    return json.loads(path.read_text(encoding="utf-8"))


def weighted_price(rows: pd.DataFrame) -> float:
    rows = rows.dropna(subset=["price"])
    return (rows["price"] * rows["weight"]).sum() / rows["weight"].sum()


def year_labels(annual: pd.DataFrame) -> dict[int, str]:
    """2023 -> "2023"; a partial year -> "2026 (Jan–Nov)"."""
    labels = {}
    for row in annual.itertuples():
        if row.is_full_year:
            labels[row.year] = str(row.year)
        else:
            first = pd.Timestamp(row.first_hour).strftime("%b")
            last = pd.Timestamp(row.last_hour).strftime("%b")
            labels[row.year] = f"{row.year} ({first}–{last})"
    return labels


def build_analysis_data() -> dict:
    """The tables of script 03b, in the shape the charts need."""
    facts = read_findings()["facts"]
    spread = read_analysis("aeso_battery_spread")
    spread = spread[spread["months"] == "same months"]
    demand = read_analysis("aeso_same_demand")
    demand = demand[demand["compared"]]
    summer = read_analysis("aeso_summer_hours")
    month_hour = read_analysis("aeso_month_hour")
    duration = read_analysis("aeso_duration_curve")
    profile = read_analysis("ieso_round_profile")
    sizes = read_analysis("ieso_price_by_size")
    large = sizes[
        (sizes["technology"] == "Battery Storage") & sizes["size"].str.startswith(">=")
    ].set_index("procurement")["weighted_avg_price"]

    heat = {}  # year -> 24 rows (hours) of 12 months; None where there is no data yet
    for year, group in month_hour.groupby("year"):
        grid = group.pivot_table(index="hour", columns="month", values="avg_price")
        grid = grid.reindex(columns=range(1, 13)).round(1).astype(object)
        heat[str(year)] = grid.where(grid.notna(), None).to_numpy().tolist()
    years = [facts["first_year"], facts["last_year"]]
    return {
        "contract": {
            "energy": round(facts["lt2e_avg_price"], 2),
            "storage_per_day": round(facts["lt2c_per_calendar_day_max"]),
        },
        "spread": [
            {
                "year": int(r.year),
                "spread": round(r.avg_spread_4h),
                "top": r.top_10pct_days_share_4h,
            }
            for r in spread.itertuples()
        ],
        "same_demand": {
            "from": demand["demand_from_mw"].tolist(),
            "to": demand["demand_to_mw"].tolist(),
            "price": {str(y): demand[f"avg_price_{y}"].round(2).tolist() for y in years},
            "hours": {str(y): demand[f"hours_{y}"].tolist() for y in years},
        },
        "summer_hours": [
            {"year": int(r.year), "hour": int(r.hour), "ratio": round(r.price_to_avg, 3)}
            for r in summer.itertuples()
        ],
        "midday": CHOICES["midday_hours"],
        "month_hour": heat,
        "duration": {
            "pct": duration.loc[duration["year"] == years[0], "pct_of_hours"].tolist(),
            "price": {
                str(year): group["price"].round(1).tolist()
                for year, group in duration.groupby("year")
            },
        },
        "storage_large": {name: round(price, 2) for name, price in large.items()},
        "partnership": [
            {
                "procurement": r.procurement,
                "share": round(r.partnered_share_of_mw, 4),
                "projects": int(r.partnered_projects),
                "of": int(r.projects),
            }
            for r in profile.itertuples()
        ],
    }


def build_data() -> dict:
    projects = load_projects()
    monthly = pd.read_csv(PROCESSED_DIR / "aeso_pool_price_monthly.csv")
    annual = pd.read_csv(PROCESSED_DIR / "aeso_pool_price_annual.csv")
    hourly = pd.read_csv(
        PROCESSED_DIR / "aeso_pool_price_hourly.csv", dtype={"hour_ending_label": str}
    )
    hourly["year"] = hourly["date"].str[:4].astype(int)
    # hour beginning, Alberta time: "2023-01-01 17:00:00-07:00" -> 17
    hourly["hour"] = hourly["datetime"].str[11:13].astype(int)

    storage = projects[projects["technology"] == "Battery Storage"]
    by_hour = hourly.groupby(["year", "hour"])["pool_price_cad_mwh"].mean().round(2)
    return {
        "procurements": PROCUREMENT_ORDER,
        "procurement_names": PROCUREMENT_NAMES,
        "technologies": [t for t in TECH_COLOURS if t in set(projects["technology"])],
        "years": [int(y) for y in annual["year"]],
        "year_labels": {str(k): v for k, v in year_labels(annual).items()},
        "colours": {
            "technology": TECH_COLOURS,
            "year": {str(k): v for k, v in YEAR_COLOURS.items()},
            "series": SERIES_COLOURS,
        },
        "projects": [
            {
                "procurement": r.procurement,
                "project": r.project_name,
                "technology": r.technology,
                "mw": round(r.contract_capacity_mw, 3),
                "price": None if pd.isna(r.price) else round(r.price, 2),
                "unit": r.price_unit,
                "weight": None if pd.isna(r.weight) else round(r.weight, 2),
                "zone": r.zone,
            }
            for r in projects.itertuples()
        ],
        "storage": [
            {
                "procurement": name,
                "price": round(weighted_price(rows), 2),
                "mw": round(rows["contract_capacity_mw"].sum(), 1),
                "projects": len(rows),
            }
            for name in PROCUREMENT_ORDER
            if not (rows := storage[storage["procurement"] == name]).empty
        ],
        "monthly": [
            {"month": r.month_start, "year": int(r.year), "price": round(r.avg_price_cad_mwh, 2)}
            for r in monthly.itertuples()
        ],
        "extremes": [
            {
                "year": int(r.year),
                "at_0": int(r.hours_at_or_below_0),
                "above_500": int(r.hours_above_500),
            }
            for r in annual.itertuples()
        ],
        "hour_of_day": [
            {"year": int(year), "hour": int(hour), "price": float(price)}
            for (year, hour), price in by_hour.items()
        ],
        **build_analysis_data(),
    }


# ---------------------------------------------------------------------------
# 2. Findings and "Data as of", calculated from the data
# ---------------------------------------------------------------------------
def long_date(value: str) -> str:
    """'2026-11-30 23:00' -> 'November 30, 2026' (Canadian English date style)."""
    day = pd.Timestamp(value)
    return f"{day:%B} {day.day}, {day.year}"


def build_text() -> dict:
    projects = load_projects()
    annual = pd.read_csv(PROCESSED_DIR / "aeso_pool_price_annual.csv")
    hourly = pd.read_csv(
        PROCESSED_DIR / "aeso_pool_price_hourly.csv", dtype={"hour_ending_label": str}
    )
    labels = year_labels(annual)
    first, last = annual.iloc[0], annual.iloc[-1]

    lt2 = projects[projects["procurement"].isin(["LT2e-1", "LT2c-1"])]
    lt2_mw = lt2["contract_capacity_mw"].sum()
    solar = lt2[lt2["technology"] == "Solar"]
    solar_mw = solar["contract_capacity_mw"].sum()
    lt2e = projects[projects["procurement"] == "LT2e-1"]
    storage = projects[projects["technology"] == "Battery Storage"]
    storage_first = weighted_price(storage[storage["procurement"] == "E-LT1"])
    storage_last = weighted_price(storage[storage["procurement"] == "LT2c-1"])

    hour = hourly["datetime"].str[11:13].astype(int)
    evening = hour.between(*EVENING_HOURS)
    year = hourly["date"].str[:4].astype(int)

    def evening_ratio(y: int) -> float:
        prices = hourly.loc[year == y, "pool_price_cad_mwh"]
        return prices[evening[year == y]].mean() / prices.mean()

    # The newest IESO results document used (dates from data/SOURCES.md, kept in the file names)
    ieso_latest = "2026-07-02"  # LT2c-1-20260702-Public-Result-Table-With-Individual-Prices.pdf
    assert ieso_latest.replace("-", "") in " ".join(projects["source_file"]), "check IESO date"

    y_first, y_last = labels[first["year"]], labels[last["year"]]
    zero_first, zero_last = first["hours_at_or_below_0"], last["hours_at_or_below_0"]
    high_first, high_last = first["hours_above_500"], last["hours_above_500"]
    evening_first, evening_last = evening_ratio(first["year"]), evening_ratio(last["year"])

    f = read_findings()["facts"]
    priced = lt2e.dropna(subset=["price"])
    below_since = f"{pd.Timestamp(f['below_lt2e_since'] + '-01'):%B %Y}"
    # Month-and-hour averages of $100/MWh or more: how many at first, and which hours are left?
    month_hour = read_analysis("aeso_month_hour")
    is_dear = month_hour["avg_price"] >= 100
    dear_first = is_dear[month_hour["year"] == first["year"]].mean()
    dear_last = month_hour.loc[is_dear & (month_hour["year"] == last["year"]), "hour"]
    return {
        "as_of": (
            f"Data as of {long_date(last['last_hour'])} for Alberta prices and "
            f"{long_date(ieso_latest)} for the latest IESO results."
        ),
        "fair": (
            f"{last['year']} data ends in November. The {first['year']} average of "
            f"${first['avg_price_cad_mwh']:,.2f} covers the full year; for January to November it "
            f"is ${f['avg_price_first_jan_nov']:,.2f}. The percentage changes in the findings "
            "compare the same months of both years."
        ),
        # Script 03b stops if this is no longer true (see its "crossover" claim)
        "answer": (
            f"On price per MWh, Alberta paid more in {first['year']} and Ontario pays more in "
            f"{last['year']}. Alberta's average market price fell from "
            f"${first['avg_price_cad_mwh']:,.2f} to ${last['avg_price_cad_mwh']:,.2f}, well below "
            f"the ${f['lt2e_avg_price']:,.2f} average of Ontario's new energy contracts."
        ),
        "tiles": [
            (
                f"${first['avg_price_cad_mwh']:,.2f} → ${last['avg_price_cad_mwh']:,.2f}",
                f"Alberta average pool price ($/MWh), {y_first} to {y_last}",
            ),
            (f"${weighted_price(lt2e):,.2f}/MWh", "Ontario: average LT2 energy contract price"),
            (
                f"−{-f['spread_change']:.0%}",
                f"Alberta: daily price spread a battery can trade, {y_first} to {last['year']} "
                "(same months)",
            ),
            (
                f"−{1 - storage_last / storage_first:.0%}",
                "Ontario: battery storage capacity price, LT2c-1 (2026) vs E-LT1 (2023)",
            ),
        ],
        # Chart titles state the takeaway; every number comes from the data
        "titles": {
            "CROSSOVER": f"Alberta's monthly price has been below Ontario's contract price every "
            f"month since {below_since}",
            "CAPACITY": f"Solar is {solar_mw / lt2_mw:.0%} of the {lt2_mw:,.0f} MW selected in "
            "LT2 Window 1",
            "PRICES": f"One low bid pulls down the LT2 energy average: "
            f"{int((priced['price'] > weighted_price(lt2e)).sum())} of {len(priced)} projects are "
            "priced above it",
            "STORAGE": f"Storage got {-f['storage_change']:.0%} cheaper, and "
            f"{-f['storage_large_change']:.0%} cheaper for large projects alone",
            "PARTNERSHIP": "Projects with at least 50% Indigenous participation went from "
            f"{f['partnered_mw_elt1']:.0%} to {f['partnered_mw_lt2']:.0%} of awarded MW",
            "MONTHLY": f"Average prices fell every year while average demand rose, from "
            f"{first['avg_ail_demand_mw']:,.0f} MW in {y_first} to "
            f"{last['avg_ail_demand_mw']:,.0f} MW in {y_last}",
            "DEMAND": f"At equal demand, prices were {-f['same_demand_change']:.0%} lower in "
            f"{last['year']} than in {first['year']}",
            "SPREAD": f"The daily price spread a battery can trade fell {-f['spread_change']:.0%}",
            "SUMMER": "Summer midday hours went from full price to a "
            f"{1 - f['midday_to_avg_last']:.0%} discount",
            "HOURS": f"Evening hours (beginning 17:00 to 20:00) were worth {evening_last:.1f} "
            f"times the average hour in {y_last}, up from {evening_first:.1f} in {y_first}",
            "EXTREMES": f"Hours at a $0 price rose from {zero_first:,} in {y_first} to "
            f"{zero_last:,} in {y_last}, while hours above $500 fell from "
            f"{high_first:,} to {high_last:,}",
            "DURATION": f"The dearest 1% of hours hold {f['top_1pct_share_last']:.0%} of the "
            f"year's value, up from {f['top_1pct_share_first']:.0%}",
            "HEAT": f"Average prices of $100 or more filled {dear_first:.0%} of the calendar in "
            f"{first['year']}; in {last['year']} they appear only between {dear_last.min()}:00 and "
            f"{dear_last.max() + 1}:00",
        },
        "findings": read_findings()["findings"],
    }


# ---------------------------------------------------------------------------
# 3. The page
# ---------------------------------------------------------------------------


def checkbox(name: str, value: str, label: str, colour: str) -> str:
    return (
        f'<label><input type="checkbox" name="{name}" value="{html.escape(value)}" checked>'
        f'<span class="swatch" style="background:{colour}"></span>{html.escape(label)}</label>'
    )


def build_page() -> str:
    data = build_data()
    text = build_text()
    options = ['<option value="All">All procurements</option>'] + [
        f'<option value="{p}"{" selected" if p == "LT2e-1" else ""}>'
        f"{html.escape(PROCUREMENT_NAMES[p])}</option>"
        for p in PROCUREMENT_ORDER
    ]
    tech_boxes = [checkbox("technology", t, t, TECH_COLOURS[t]) for t in data["technologies"]]
    year_boxes = [
        checkbox("year", str(y), data["year_labels"][str(y)], YEAR_COLOURS[y])
        for y in data["years"]
    ]
    tiles = [
        f'<div class="tile"><div class="value">{html.escape(v)}</div>'
        f'<div class="label">{html.escape(label)}</div></div>'
        for v, label in text["tiles"]
    ]
    cards = [
        f'<article class="card"><p class="tag">{html.escape(f["market"])}</p>'
        f"<h3>{html.escape(f['insight'])}</h3><p>{html.escape(f['evidence'])}</p>"
        f'<p class="so-what"><strong>So what?</strong> {html.escape(f["so_what"])}</p>'
        f"<details><summary>Limits</summary><p>{html.escape(f['limit'])}</p></details></article>"
        for f in text["findings"]
    ]
    # "</" must not appear inside the JSON script block (it would end the block early)
    data_json = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    page = TEMPLATE_PATH.read_text(encoding="utf-8")
    for token, value in {
        "__PLOTLY_JS__": PLOTLY_JS,
        "__AS_OF__": html.escape(text["as_of"]),
        "__FAIR__": html.escape(text["fair"]),
        "__REPO_URL__": REPO_URL,
        "__FRENCH_URL__": FRENCH_README_URL,
        "__TILES__": "".join(tiles),
        "__ANSWER__": html.escape(text["answer"]),
        "__CARDS__": "".join(cards),
        "__PROCUREMENT_OPTIONS__": "".join(options),
        "__TECH_BOXES__": "".join(tech_boxes),
        "__YEAR_BOXES__": "".join(year_boxes),
        **{f"__TITLE_{name}__": html.escape(title) for name, title in text["titles"].items()},
        "__DATA__": data_json,
    }.items():
        page = page.replace(token, value)
    return page


def main(output_path: Path = OUTPUT_PATH) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    # newline="\n": same bytes on Windows, Mac and Linux
    output_path.write_text(build_page(), encoding="utf-8", newline="\n")
    # .nojekyll: GitHub Pages serves the files as they are (no Jekyll processing)
    (output_path.parent / ".nojekyll").write_text("", encoding="utf-8")
    size_kb = output_path.stat().st_size / 1024
    print(f"Dashboard written: {output_path} ({size_kb:,.0f} KB)")


if __name__ == "__main__":
    main()

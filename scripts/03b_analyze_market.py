"""Deeper market analysis: the patterns behind the headline averages.

Run:  python scripts/03b_analyze_market.py   (after scripts 01-03)

Input   data/processed/*.csv, and the analysis choices in config.toml
Output  data/processed/analysis/
  aeso_price_shape.csv      per year: average, median, volatility, value of the top hours
  aeso_battery_spread.csv   per year: dearest minus cheapest hours of each day
  aeso_same_demand.csv      first and last year compared at equal demand
  aeso_midday_discount.csv  per year: midday price against the average, April to September
  aeso_summer_hours.csv     price by hour of day, April to September, against the average
  aeso_zero_price_runs.csv  per year: how the $0 hours cluster
  aeso_month_hour.csv       average price per year, month and hour of day (heatmap)
  aeso_duration_curve.csv   price exceeded during x% of the hours, per year
  ieso_leave_one_out.csv    LT2e-1 average price without each project in turn
  ieso_price_by_size.csv    prices of large and small projects, per procurement
  ieso_round_profile.csv    who wins: participation, zone, technology, size
  ieso_developers.csv       MW per developer name and procurement
  market_comparison.csv     Ontario contract prices next to Alberta market prices
  key_findings.json         the findings (insight, evidence, so what, limit) + their numbers

Two rules keep the comparisons fair
-----------------------------------
1. The last year may be partial (2026 ends in November). Each yearly table has two sets of
   rows: "all months", and "same months" (January to November of every year). Changes between
   years are always calculated on the same months.
2. Every sentence in key_findings.json is guarded by claim(): if new data stops supporting
   it, the script fails instead of publishing a sentence that is no longer true.
"""

import json
import tomllib
from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"
OUT_DIR = PROCESSED_DIR / "analysis"
CONFIG = tomllib.loads((PROJECT_ROOT / "config.toml").read_text(encoding="utf-8"))
CHOICES = CONFIG["analysis"]

ALL_MONTHS, SAME_MONTHS = "all months", "same months"


# ---------------------------------------------------------------------------
# 1. Load
# ---------------------------------------------------------------------------
def load_hourly() -> pd.DataFrame:
    hourly = pd.read_csv(
        PROCESSED_DIR / "aeso_pool_price_hourly.csv", dtype={"hour_ending_label": str}
    )
    # Local time is text: "2023-01-01 17:00:00-07:00" -> year 2023, month 1, hour beginning 17
    hourly["year"] = hourly["datetime"].str[:4].astype(int)
    hourly["month"] = hourly["datetime"].str[5:7].astype(int)
    hourly["hour"] = hourly["datetime"].str[11:13].astype(int)
    hourly = hourly.rename(columns={"pool_price_cad_mwh": "price", "ail_demand_mw": "demand"})
    return hourly.dropna(subset=["price"])  # an hour without a price is never guessed


def load_projects() -> pd.DataFrame:
    """Every IESO project, with the weight IESO uses for its average prices."""
    projects = pd.concat(
        [
            pd.read_csv(PROCESSED_DIR / "ieso_lt1_elt1_projects.csv"),
            pd.read_csv(PROCESSED_DIR / "ieso_lt2_projects.csv"),
        ],
        ignore_index=True,
    )
    # Energy prices are weighted by expected MWh, capacity prices by contract MW
    is_energy = projects["price_unit"] == "$/MWh"
    projects["weight"] = projects["contract_capacity_mw"].where(
        ~is_energy, projects["expected_annual_production_mwh"]
    )
    return projects


def weighted_price(projects: pd.DataFrame) -> float:
    priced = projects.dropna(subset=["price"])
    return (priced["price"] * priced["weight"]).sum() / priced["weight"].sum()


def per_year(hourly: pd.DataFrame, calculate) -> pd.DataFrame:
    """Run calculate(rows of one year) for every year: on all months, then on the same months."""
    last_year = hourly["year"].max()
    last_month = hourly.loc[hourly["year"] == last_year, "month"].max()
    rows = []
    for months, data in [
        (ALL_MONTHS, hourly),
        (SAME_MONTHS, hourly[hourly["month"] <= last_month]),
    ]:
        for year, group in data.groupby("year"):
            rows.append({"months": months, "year": year, **calculate(group)})
    return pd.DataFrame(rows)


# ---------------------------------------------------------------------------
# 2. Alberta: the shape of prices
# ---------------------------------------------------------------------------
def top_share(values: pd.Series, share: float) -> float:
    """Part of the total that comes from the highest values (share=0.01: the top 1%)."""
    ranked = values.sort_values(ascending=False)
    return ranked.head(round(len(ranked) * share)).sum() / ranked.sum()


def price_shape(year: pd.DataFrame) -> dict:
    price = year["price"]
    evening = price[year["hour"].between(*CHOICES["evening_hours"])]
    return {
        "hours": len(price),
        "avg_price": price.mean(),
        "median_price": price.median(),
        "std_price": price.std(),
        "std_to_avg": price.std() / price.mean(),  # volatility relative to the price level
        # Share of a year's revenue earned in the dearest hours, for 1 MW running all the time
        "top_1pct_hours_share": top_share(price, 0.01),
        "top_5pct_hours_share": top_share(price, 0.05),
        "evening_avg_price": evening.mean(),
        "evening_to_avg": evening.mean() / price.mean(),
        "evening_premium": evening.mean() - price.mean(),
    }


def daily_spread(hourly: pd.DataFrame, n_hours: int) -> pd.Series:
    """For each day, the n dearest hours minus the n cheapest hours, in $ per MW.

    This is what 1 MW of battery with n hours of storage would earn from one cycle that day
    if it knew all prices in advance and lost no energy. A real battery earns less, so the
    spread is a ceiling for one cycle a day.
    """
    by_day = hourly.sort_values("price").groupby("date")["price"]  # each day: cheapest first
    return by_day.apply(lambda price: price.tail(n_hours).sum() - price.head(n_hours).sum())


def battery_spread(year: pd.DataFrame) -> dict:
    row = {"days": year["date"].nunique()}
    for n_hours in CHOICES["spread_hours"]:
        spread = daily_spread(year, n_hours)
        row |= {
            f"avg_spread_{n_hours}h": spread.mean(),
            f"median_spread_{n_hours}h": spread.median(),
            f"top_10pct_days_share_{n_hours}h": top_share(spread, 0.10),
            f"quiet_days_share_{n_hours}h": (spread < CHOICES["quiet_day_spread"]).mean(),
        }
    return row


def same_demand(hourly: pd.DataFrame) -> pd.DataFrame:
    """Average price in the first and last year, in hours with the same demand.

    If prices had fallen because people used less power, hours with equal demand would
    still have similar prices. They do not, so demand is not the explanation.
    """
    first, last = hourly["year"].min(), hourly["year"].max()
    last_month = hourly.loc[hourly["year"] == last, "month"].max()
    step = CHOICES["demand_step_mw"]
    data = hourly[hourly["year"].isin([first, last]) & (hourly["month"] <= last_month)]
    data = data.assign(demand_from_mw=(data["demand"] // step * step).astype(int))
    # One row per demand step, one column per year
    hours = data.pivot_table(index="demand_from_mw", columns="year", values="price", aggfunc="size")
    price = data.pivot_table(index="demand_from_mw", columns="year", values="price", aggfunc="mean")
    table = pd.DataFrame(
        {
            "demand_to_mw": hours.index + step,
            f"hours_{first}": hours[first],
            f"hours_{last}": hours[last],
            f"avg_price_{first}": price[first],
            f"avg_price_{last}": price[last],
        }
    )
    hour_columns = [f"hours_{first}", f"hours_{last}"]
    table[hour_columns] = table[hour_columns].fillna(0).astype(int)
    table["compared"] = (table[hour_columns] >= CHOICES["min_hours_per_step"]).all(axis=1)
    return table.reset_index()


def same_demand_averages(table: pd.DataFrame, first: int, last: int) -> tuple:
    """Both years' average price, using the FIRST year's mix of demand levels for both."""
    both = table[table["compared"]]
    weight = both[f"hours_{first}"]
    averages = [(both[f"avg_price_{y}"] * weight).sum() / weight.sum() for y in (first, last)]
    covered = weight.sum() / table[f"hours_{first}"].sum()
    return (*averages, covered)


def midday_discount(hourly: pd.DataFrame) -> pd.DataFrame:
    """Midday prices against all hours, April to September (complete in every year)."""
    season = hourly[hourly["month"].between(*CHOICES["midday_months"])]
    rows = []
    for year, group in season.groupby("year"):
        midday = group.loc[group["hour"].between(*CHOICES["midday_hours"]), "price"]
        rows.append(
            {
                "year": year,
                "midday_hours": len(midday),
                "midday_avg_price": midday.mean(),
                "season_avg_price": group["price"].mean(),
                "midday_to_avg": midday.mean() / group["price"].mean(),
                "midday_share_at_0": (midday <= 0).mean(),
            }
        )
    return pd.DataFrame(rows)


def summer_hours(hourly: pd.DataFrame) -> pd.DataFrame:
    """Price by hour of day, April to September, divided by the average price of the season."""
    season = hourly[hourly["month"].between(*CHOICES["midday_months"])]
    average = season.groupby("year")["price"].mean()
    table = season.groupby(["year", "hour"])["price"].mean().rename("avg_price").reset_index()
    table["price_to_avg"] = table["avg_price"] / table["year"].map(average)
    return table


def zero_price_runs(year: pd.DataFrame) -> dict:
    """How the $0 hours cluster: a block = $0 hours that follow each other."""
    at_zero = year["price"] <= 0
    block = (at_zero != at_zero.shift()).cumsum()  # a new number each time the state changes
    lengths = at_zero.groupby(block).sum()
    lengths = lengths[lengths > 0]
    long_blocks = lengths[lengths >= CHOICES["long_run_hours"]]
    zero_hours = year[at_zero]
    return {
        "hours_at_0": int(at_zero.sum()),
        "share_of_hours_at_0": at_zero.mean(),
        "blocks": len(lengths),
        "longest_block_hours": int(lengths.max()),
        "share_in_long_blocks": long_blocks.sum() / lengths.sum(),
        "days_with_a_0_hour": zero_hours["date"].nunique(),
        "share_of_days_with_a_0_hour": zero_hours["date"].nunique() / year["date"].nunique(),
        "share_of_0_hours_at_midday": zero_hours["hour"].between(*CHOICES["midday_hours"]).mean(),
    }


def month_hour(hourly: pd.DataFrame) -> pd.DataFrame:
    hourly = hourly.assign(at_zero=hourly["price"] <= 0)
    groups = hourly.groupby(["year", "month", "hour"])
    return groups.agg(avg_price=("price", "mean"), share_at_0=("at_zero", "mean")).reset_index()


def duration_curve(hourly: pd.DataFrame) -> pd.DataFrame:
    """Prices ranked from dearest to cheapest: the price exceeded during x% of the hours."""
    percents = [step / 2 for step in range(0, 201)]  # 0, 0.5, 1 ... 100
    curves = []
    for year, group in hourly.groupby("year"):
        prices = group["price"].quantile([1 - p / 100 for p in percents]).to_numpy()
        curves.append(pd.DataFrame({"year": year, "pct_of_hours": percents, "price": prices}))
    return pd.concat(curves, ignore_index=True)


# ---------------------------------------------------------------------------
# 3. Ontario: how solid are the averages, and who wins?
# ---------------------------------------------------------------------------
def leave_one_out(projects: pd.DataFrame) -> pd.DataFrame:
    """The LT2e-1 average price again, leaving out one project each time."""
    energy = projects[projects["procurement"] == "LT2e-1"].dropna(subset=["price"])
    rows = []
    for project in energy.itertuples():
        without_it = weighted_price(energy.drop(project.Index))
        rows.append(
            {
                "project_left_out": project.project_name,
                "technology": project.technology,
                "contract_capacity_mw": project.contract_capacity_mw,
                "price": project.price,
                "avg_price_without_it": without_it,
                "change": without_it - weighted_price(energy),
            }
        )
    return pd.DataFrame(rows).sort_values("change", ascending=False, ignore_index=True)


def price_by_size(projects: pd.DataFrame) -> pd.DataFrame:
    """Solar and storage prices, for large and small projects apart."""
    limit = CHOICES["large_project_mw"]
    compared = projects[projects["technology"].isin(["Solar", "Battery Storage"])]
    rows = []
    for (technology, procurement), group in compared.dropna(subset=["price"]).groupby(
        ["technology", "procurement"]
    ):
        large = group["contract_capacity_mw"] >= limit
        sizes = [("all", group), (f">= {limit} MW", group[large]), (f"< {limit} MW", group[~large])]
        for size, part in sizes:
            if part.empty:
                continue
            rows.append(
                {
                    "technology": technology,
                    "procurement": procurement,
                    "size": size,
                    "projects": len(part),
                    "contract_mw": part["contract_capacity_mw"].sum(),
                    "weighted_avg_price": weighted_price(part),
                    "price_unit": part["price_unit"].iloc[0],
                }
            )
    return pd.DataFrame(rows)


def round_profile(projects: pd.DataFrame) -> pd.DataFrame:
    """What the winners of each procurement look like, as shares of contract MW."""
    rows = []
    for procurement in ["E-LT1", "LT1", "LT2e-1", "LT2c-1"]:  # date order
        group = projects[projects["procurement"] == procurement]
        mw = group["contract_capacity_mw"]
        participation = group["indigenous_participation_pct"]
        partnered = participation >= CHOICES["participation_pct"]
        northern = group["zone"].isin(CHOICES["northern_zones"])
        rows.append(
            {
                "procurement": procurement,
                "projects": len(group),
                "contract_mw": mw.sum(),
                "partnered_projects": int(partnered.sum()),
                "partnered_share_of_mw": mw[partnered].sum() / mw.sum(),
                "projects_at_exactly_50pct": int((participation == 50).sum()),
                "max_participation_pct": participation.max(),
                "northern_share_of_mw": mw[northern].sum() / mw.sum(),
                "gas_share_of_mw": mw[group["technology"] == "Gas"].sum() / mw.sum(),
                "median_storage_mw": mw[group["technology"] == "Battery Storage"].median(),
            }
        )
    return pd.DataFrame(rows)


def developers(projects: pd.DataFrame) -> pd.DataFrame:
    """MW per developer, grouped only where IESO prints the developer's name."""
    names = projects["proponent"].fillna("") + " " + projects["qualified_applicant"].fillna("")
    developer = projects["proponent"].copy()
    for search_text, name in CONFIG["developers"].items():
        developer[names.str.lower().str.contains(search_text, regex=False)] = name
    table = (
        projects.assign(developer=developer)
        .groupby(["procurement", "developer"], as_index=False)
        .agg(projects=("project_name", "size"), contract_mw=("contract_capacity_mw", "sum"))
    )
    total = table.groupby("procurement")["contract_mw"].transform("sum")
    table["share_of_mw"] = table["contract_mw"] / total
    return table.sort_values(
        ["procurement", "contract_mw", "developer"], ascending=[True, False, True]
    )


# ---------------------------------------------------------------------------
# 4. Ontario contract prices next to Alberta market prices
# ---------------------------------------------------------------------------
def market_comparison(hourly: pd.DataFrame, projects: pd.DataFrame) -> pd.DataFrame:
    lt2e_price = weighted_price(projects[projects["procurement"] == "LT2e-1"])
    lt2c_price = weighted_price(projects[projects["procurement"] == "LT2c-1"])
    rows = []
    for year, group in hourly.groupby("year"):
        row = {
            "year": year,
            "alberta_avg_price": group["price"].mean(),
            "lt2e_avg_price": lt2e_price,
            "alberta_to_lt2e": group["price"].mean() / lt2e_price,
            "share_of_hours_above_lt2e": (group["price"] > lt2e_price).mean(),
            # Business days are weekdays, so at most 5 days in 7. Holidays lower this
            # further: the value per calendar day is a maximum.
            "lt2c_price_per_calendar_day_max": lt2c_price * 5 / 7,
        }
        for n_hours in CHOICES["spread_hours"]:
            row[f"alberta_spread_{n_hours}h_per_day"] = daily_spread(group, n_hours).mean()
        rows.append(row)
    return pd.DataFrame(rows)


def months_below(hourly: pd.DataFrame, price: float) -> tuple[str, int]:
    """Since which month, and for how many months in a row, Alberta's average is below a price."""
    monthly = hourly.groupby(["year", "month"])["price"].mean()
    count = 0
    for average in reversed(monthly.tolist()):  # from the newest month, going back
        if average >= price:
            break
        count += 1
    if count == 0:
        return "", 0
    year, month = monthly.index[-count]
    return f"{year}-{month:02d}", count


# ---------------------------------------------------------------------------
# 5. The numbers behind the findings
# ---------------------------------------------------------------------------
def alberta_facts(tables: dict[str, pd.DataFrame], first: int, last: int) -> dict:
    def value(table: str, year: int, column: str, months: str = ALL_MONTHS) -> float:
        rows = tables[table][tables[table]["year"] == year]
        if "months" in rows:
            rows = rows[rows["months"] == months]
        return float(rows[column].item())

    facts = {}
    for name, year in [("first", first), ("last", last)]:
        spread, runs = "aeso_battery_spread", "aeso_zero_price_runs"
        shape = "aeso_price_shape"
        facts |= {
            f"avg_price_{name}": value("aeso_price_shape", year, "avg_price"),
            f"evening_to_avg_{name}": value("aeso_price_shape", year, "evening_to_avg"),
            f"avg_price_{name}_jan_nov": value(shape, year, "avg_price", SAME_MONTHS),
            f"evening_premium_{name}_jan_nov": value(shape, year, "evening_premium", SAME_MONTHS),
            f"top_1pct_share_{name}": value("aeso_price_shape", year, "top_1pct_hours_share"),
            f"top_5pct_share_{name}": value("aeso_price_shape", year, "top_5pct_hours_share"),
            f"spread_{name}": value(spread, year, "avg_spread_4h", SAME_MONTHS),
            f"spread_8h_{name}": value(spread, year, "avg_spread_8h", SAME_MONTHS),
            f"top_days_{name}": value(spread, year, "top_10pct_days_share_4h", SAME_MONTHS),
            f"above_lt2e_{name}": value("market_comparison", year, "share_of_hours_above_lt2e"),
            f"midday_to_avg_{name}": value("aeso_midday_discount", year, "midday_to_avg"),
            f"midday_at_0_{name}": value("aeso_midday_discount", year, "midday_share_at_0"),
            f"long_blocks_{name}": value(runs, year, "share_in_long_blocks"),
            f"longest_block_{name}": value(runs, year, "longest_block_hours"),
            f"days_with_0_{name}": value(runs, year, "share_of_days_with_a_0_hour"),
        }
    facts["spread_change"] = facts["spread_last"] / facts["spread_first"] - 1
    facts["top_days_count"] = round(value("aeso_battery_spread", last, "days") * 0.10)

    demand = tables["aeso_same_demand"]
    price_first, price_last, covered = same_demand_averages(demand, first, last)
    facts |= {
        "same_demand_first": price_first,
        "same_demand_last": price_last,
        "same_demand_change": price_last / price_first - 1,
        "same_demand_hours_covered": covered,
    }
    return facts


def ontario_facts(tables: dict[str, pd.DataFrame], projects: pd.DataFrame) -> dict:
    priced = projects[projects["procurement"] == "LT2e-1"].dropna(subset=["price"])
    average = weighted_price(priced)
    top = tables["ieso_leave_one_out"].iloc[0]  # the project that moves the average most
    sizes = tables["ieso_price_by_size"].set_index(["technology", "procurement", "size"])
    size_price = sizes["weighted_avg_price"]
    limit = CHOICES["large_project_mw"]
    profile = tables["ieso_round_profile"].set_index("procurement")
    partnered_mw = profile["partnered_share_of_mw"]

    # How much solar or wind would fill the gap to IESO's energy target, at Window 1 yields?
    target_mwh = CHOICES["lt2e_energy_target_twh"] * 1e6
    gap_mwh = target_mwh - priced["expected_annual_production_mwh"].sum()
    by_technology = priced.groupby("technology")[
        ["expected_annual_production_mwh", "contract_capacity_mw"]
    ].sum()
    mwh_per_mw = (
        by_technology["expected_annual_production_mwh"] / by_technology["contract_capacity_mw"]
    )

    facts = {
        "lt2e_avg_price": average,
        "lt2e_median_price": float(priced["price"].median()),
        "lt2e_projects": len(priced),
        "lt2e_projects_above_avg": int((priced["price"] > average).sum()),
        "lowest_bid_project": top["project_left_out"],
        "lowest_bid_moves_avg_most": bool(
            tables["ieso_leave_one_out"]["change"].abs().idxmax() == 0  # 0 = the first row
            and top["price"] == priced["price"].min()
        ),
        "lowest_bid_mw": float(top["contract_capacity_mw"]),
        "lowest_bid_price": float(top["price"]),
        "lt2e_avg_without_lowest": float(top["avg_price_without_it"]),
        "solar_large_price": float(size_price["Solar", "LT2e-1", f">= {limit} MW"]),
        "solar_large_without_lowest": weighted_price(
            priced[
                (priced["technology"] == "Solar")
                & (priced["contract_capacity_mw"] >= limit)
                & (priced["project_name"] != top["project_left_out"])
            ]
        ),
        "solar_small_price": float(size_price["Solar", "LT2e-1", f"< {limit} MW"]),
        "lt2c_per_calendar_day_max": float(
            tables["market_comparison"]["lt2c_price_per_calendar_day_max"].iloc[-1]
        ),
        "partnered_mw_elt1": float(partnered_mw["E-LT1"]),
        "partnered_mw_lt1": float(partnered_mw["LT1"]),
        "partnered_mw_lt2": float(partnered_mw[["LT2e-1", "LT2c-1"]].min()),
        "partnered_projects": int(profile["partnered_projects"].sum()),
        "partnered_at_exactly_50": int(profile["projects_at_exactly_50pct"].sum()),
        "max_participation": float(profile["max_participation_pct"].max()),
        "northern_mw_lt2e": float(profile.loc["LT2e-1", "northern_share_of_mw"]),
        "gap_gwh": gap_mwh / 1e3,
        "gap_as_solar_mw": float(gap_mwh / mwh_per_mw["Solar"]),
        "gap_as_wind_mw": float(gap_mwh / mwh_per_mw["Wind"]),
    }
    for name, size in [("storage", "all"), ("storage_large", f">= {limit} MW")]:
        for procurement in ["E-LT1", "LT1", "LT2c-1"]:
            key = f"{name}_price_{procurement.replace('-', '').lower()}"  # storage_price_elt1
            facts[key] = float(size_price["Battery Storage", procurement, size])
        facts[f"{name}_change"] = facts[f"{name}_price_lt2c1"] / facts[f"{name}_price_elt1"] - 1
    return facts


# ---------------------------------------------------------------------------
# 6. The findings, in words
# ---------------------------------------------------------------------------
def claim(is_true: bool, statement: str) -> None:
    """Stop the pipeline if the data no longer supports a sentence we are about to publish."""
    if not is_true:
        raise ValueError(f"The data no longer supports this finding, rewrite it: {statement}")


def money(value: float, decimals: int = 2) -> str:
    return f"${value:,.{decimals}f}"


def write_findings(f: dict) -> list[dict]:
    """f = the facts. Each finding reads: insight -> evidence -> so what -> limit."""
    first, last = f["first_year"], f["last_year"]
    midday_start, midday_end = CHOICES["midday_hours"]
    level = f"{CHOICES['participation_pct']}%"
    below_since = f"{pd.Timestamp(f['below_lt2e_since'] + '-01'):%B %Y}"  # "February 2024"
    closest = f"{pd.Timestamp(f['closest_month'] + '-01'):%B %Y}"

    claim(f["avg_price_first"] > f["lt2e_avg_price"] > f["avg_price_last"], "crossover")
    claim(f["months_below_lt2e"] >= 12, "crossover: below the contract price for a year or more")
    claim(f["spread_change"] < -0.5, "battery: the spread fell by more than half")
    claim(f["evening_to_avg_last"] > f["evening_to_avg_first"], "battery: the ratio grew")
    claim(f["same_demand_change"] < -0.5, "same_demand: much lower price at equal demand")
    claim(f["same_demand_hours_covered"] > 0.8, "same_demand: covers most hours")
    claim(f["midday_to_avg_first"] >= 1 > 0.75 > f["midday_to_avg_last"], "midday: discount")
    claim(f["long_blocks_last"] > 0.5, "midday: most $0 hours come in long blocks")
    claim(f["lt2e_projects_above_avg"] > f["lt2e_projects"] / 2, "one_bid: most bids are higher")
    claim(f["lowest_bid_moves_avg_most"], "one_bid: the lowest bid moves the average most")
    claim(f["partnered_mw_elt1"] < f["partnered_mw_lt1"] < f["partnered_mw_lt2"], "partnership")
    claim(f["partnered_mw_lt2"] == 1, "partnership: all LT2 projects")

    return [
        {
            "id": "crossover",
            "market": "Ontario and Alberta",
            "insight": "Alberta's market price went from well above an Ontario contract price "
            "to well below it.",
            "evidence": f"Alberta averaged {money(f['avg_price_first'])}/MWh in {first} and "
            f"{money(f['avg_price_last'])} in {last} (January to November). Ontario's LT2 energy "
            f"contracts average {money(f['lt2e_avg_price'])}. Alberta's monthly average has been "
            f"below that every month since {below_since} (closest: "
            f"{money(f['closest_month_price'])} in {closest}). Single hours above it fell from "
            f"{f['above_lt2e_first']:.0%} of {first} to {f['above_lt2e_last']:.0%} of {last}.",
            "so_what": "At these prices, new wind or solar in Alberta needs a power purchase "
            "agreement or other revenue to match an LT2 contract. In Ontario the price is set by "
            "contract, so the risk is winning it and building on budget.",
            # 20 years and May 2030: IESO, LT2 Window 1 results overview (April 2026), pages 3, 11
            "limit": "The two prices apply to different years: Ontario's 20-year contracts pay "
            "once a project is running, which IESO expects from May 2030, while Alberta's prices "
            f"are those of {first} to {last}. This compares today's signals; it is not a forecast. "
            "Build costs and output are not modelled.",
        },
        {
            "id": "battery",
            "market": "Alberta and Ontario",
            "insight": "Alberta's evening premium grew as a ratio, but the daily spread a battery "
            f"can trade fell {-f['spread_change']:.0%}.",
            "evidence": f"Evening prices went from {f['evening_to_avg_first']:.1f} to "
            f"{f['evening_to_avg_last']:.1f} times the average. But the gap between a day's four "
            f"dearest and four cheapest hours fell from {money(f['spread_first'], 0)} to "
            f"{money(f['spread_last'], 0)} per MW (January to November, {first} and {last}). The "
            f"best 10% of days now hold {f['top_days_last']:.0%} of it, up from "
            f"{f['top_days_first']:.0%}.",
            "so_what": "A battery that lives on daily price swings now depends on about "
            f"{f['top_days_count']} days a year. For scale, Ontario's LT2 storage contracts pay "
            f"at most {money(f['lt2c_per_calendar_day_max'], 0)} per MW per calendar day, but "
            "they pay it all year.",
            "limit": "The spread is a ceiling: one cycle a day, perfect foresight, no losses. With "
            f"eight hours of storage it is {money(f['spread_8h_last'], 0)}, down from "
            f"{money(f['spread_8h_first'], 0)}. Operating reserve revenue and contract obligations "
            "are not included.",
        },
        {
            "id": "same_demand",
            "market": "Alberta",
            "insight": "Demand does not explain Alberta's price fall: at equal demand, prices are "
            f"{-f['same_demand_change']:.0%} lower.",
            "evidence": f"In hours with the same demand, the average price fell from "
            f"{money(f['same_demand_first'])}/MWh in {first} to {money(f['same_demand_last'])} in "
            f"{last} (January to November, weighted by {first}'s demand levels, covering "
            f"{f['same_demand_hours_covered']:.0%} of its hours).",
            "so_what": "Do not count on load growth alone to bring prices back. Watch the supply "
            "side: new capacity, gas prices and how generators offer their power.",
            "limit": "This sets demand aside. It does not show which supply factor did it: the "
            "project has no generation or gas price data.",
        },
        {
            "id": "midday",
            "market": "Alberta",
            "insight": "Summer midday hours, when solar produces most, went from full price to a "
            f"{1 - f['midday_to_avg_last']:.0%} discount.",
            "evidence": f"From April to September, prices between {midday_start}:00 and "
            f"{midday_end + 1}:00 were {f['midday_to_avg_first']:.2f} times the average in {first} "
            f"and {f['midday_to_avg_last']:.2f} times in {last}, when {f['midday_at_0_last']:.0%} "
            f"of those hours paid $0. Across all months, {f['long_blocks_last']:.0%} of $0 hours "
            f"came in blocks of {CHOICES['long_run_hours']} hours or more; the longest lasted "
            f"{f['longest_block_last']:.0f} hours.",
            "so_what": "Value an Alberta solar project on midday prices, not on the average "
            "price. A four-hour battery is too short to carry output past these long blocks.",
            "limit": "Midday hours stand in for solar output. A true capture price needs hourly "
            "generation data, which this project does not have.",
        },
        {
            "id": "one_bid",
            "market": "Ontario",
            "insight": "One low bid pulls down Ontario's LT2 energy average; most winners bid "
            "higher.",
            "evidence": f"{f['lowest_bid_project']} ({f['lowest_bid_mw']:.0f} MW) won at "
            f"{money(f['lowest_bid_price'])}/MWh. Without it, the average rises from "
            f"{money(f['lt2e_avg_price'])} to {money(f['lt2e_avg_without_lowest'])}. "
            f"{f['lt2e_projects_above_avg']} of the {f['lt2e_projects']} priced projects are above "
            f"the average, and the middle price is {money(f['lt2e_median_price'])}.",
            "so_what": "Compare a Window 2 bid with projects of its own size: solar of "
            f"{CHOICES['large_project_mw']} MW or more averaged {money(f['solar_large_price'])} "
            f"({money(f['solar_large_without_lowest'])} without {f['lowest_bid_project']}), "
            f"smaller solar {money(f['solar_small_price'])}.",
            "limit": f"Only {f['lt2e_projects']} prices, and only winners: IESO's results do not "
            "show losing bids.",
        },
        {
            "id": "partnership",
            "market": "Ontario",
            "insight": f"Projects with at least {level} Indigenous participation went from a third "
            "of awarded capacity to all of it.",
            "evidence": f"They hold {f['partnered_mw_elt1']:.0%} of contract MW in E-LT1 (2023), "
            f"{f['partnered_mw_lt1']:.0%} in LT1 and {f['partnered_mw_lt2']:.0%} in LT2 Window 1. "
            f"Of these {f['partnered_projects']} projects, {f['partnered_at_exactly_50']} are at "
            f"exactly 50% and none is above {f['max_participation']:.0f}%.",
            "so_what": f"Treat a {level} partnership as the starting point of an Ontario bid, and "
            "agree on it well before the RFP closes.",
            "limit": "Describes who won. Without losing bids, it cannot show how much "
            "participation improved a bid's chances.",
        },
    ]


# ---------------------------------------------------------------------------
# 7. Run
# ---------------------------------------------------------------------------
def build_tables(hourly: pd.DataFrame, projects: pd.DataFrame) -> dict[str, pd.DataFrame]:
    return {
        "aeso_price_shape": per_year(hourly, price_shape),
        "aeso_battery_spread": per_year(hourly, battery_spread),
        "aeso_same_demand": same_demand(hourly),
        "aeso_midday_discount": midday_discount(hourly),
        "aeso_summer_hours": summer_hours(hourly),
        "aeso_zero_price_runs": per_year(hourly, zero_price_runs),
        "aeso_month_hour": month_hour(hourly),
        "aeso_duration_curve": duration_curve(hourly),
        "ieso_leave_one_out": leave_one_out(projects),
        "ieso_price_by_size": price_by_size(projects),
        "ieso_round_profile": round_profile(projects),
        "ieso_developers": developers(projects),
        "market_comparison": market_comparison(hourly, projects),
    }


def main(out_dir: Path = OUT_DIR) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    hourly, projects = load_hourly(), load_projects()
    tables = build_tables(hourly, projects)
    for name, table in tables.items():
        table.round(4).to_csv(out_dir / f"{name}.csv", index=False, lineterminator="\n")
        print(f"Saved {name}.csv: {len(table):,} rows")

    first, last = int(hourly["year"].min()), int(hourly["year"].max())
    facts = {
        "first_year": first,
        "last_year": last,
        **alberta_facts(tables, first, last),
        **ontario_facts(tables, projects),
    }
    since, count = months_below(hourly, facts["lt2e_avg_price"])
    facts |= {"below_lt2e_since": since, "months_below_lt2e": count}
    # The month that came closest to Ontario's price since then
    months = hourly.groupby(["year", "month"])["price"].mean().tail(max(count, 1))
    year, month = months.idxmax()
    facts |= {"closest_month": f"{year}-{month:02d}", "closest_month_price": float(months.max())}
    findings = write_findings(facts)
    rounded = {key: round(v, 4) if isinstance(v, float) else v for key, v in facts.items()}
    text = json.dumps({"findings": findings, "facts": rounded}, indent=2, ensure_ascii=False)
    (out_dir / "key_findings.json").write_text(text + "\n", encoding="utf-8", newline="\n")
    print(f"Saved key_findings.json: {len(findings)} findings\n")
    for finding in findings:
        print(f"- {finding['insight']}\n    {finding['evidence']}")


if __name__ == "__main__":
    main()

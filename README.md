# Ontario–Alberta Power Price Analyzer

*Ontario contract prices for wind, solar and battery storage, and Alberta's hourly market prices*

**Where is a new wind, solar or battery project better paid: on an Ontario contract or in Alberta's open market?**
This project answers with public data: four IESO procurements (47 projects) and 34,319 hourly AESO prices, turned from raw files into tested findings with one command.
The result is an interactive dashboard, an Excel workbook, a Power BI report and this brief, in English and French.

**[Open the interactive dashboard](https://surajsonule.github.io/ontario-alberta-power-price-analyzer/)** (nothing to install) · [Excel workbook](outputs/excel/Ontario_Alberta_Power_Price_Analyzer.xlsx) · [Power BI report](#power-bi-report) · [How to run it](#8-how-to-run) · *[Version française](README_FR.md)*

Data as of December 2026: IESO results published April–July 2026; AESO hourly prices
January 2023 to November 2026.

---

## Key findings

![Alberta monthly average pool price against Ontario's LT2 contract price](outputs/charts/png/04_aeso_monthly_price.png)

1. **Alberta's market price went from well above an Ontario contract price to well below it.**
   It averaged $133.63/MWh in 2023 and $33.84 in 2026 (January–November). Ontario's LT2 energy
   contracts average $88.84, and Alberta's monthly average has been below that every month
   since February 2024 (closest: $88.62 in July 2024).
   *So what:* at these prices, new wind or solar in Alberta needs a power purchase agreement or
   other revenue to match an LT2 contract. In Ontario, the risk is winning the contract and
   building on budget.
2. **Alberta's evening premium grew as a ratio, but the daily spread a battery can trade fell
   71%.** Evening prices went from 1.7 to 2.0 times the average. But the gap between a day's
   four dearest and four cheapest hours fell from $1,246 to $357 per MW, and the best 10% of
   days now hold 57% of it, up from 26%.
   *So what:* a battery that lives on daily price swings now depends on about 33 days a year.
3. **Demand does not explain Alberta's price fall: at equal demand, prices are 83% lower.** In
   hours with the same demand, the average fell from $148.40/MWh in 2023 to $25.46 in 2026.
   *So what:* do not count on load growth alone to bring prices back. Watch the supply side.
4. **Summer midday hours, when solar produces most, went from full price to a 40% discount.**
   From April to September, they were worth 1.03 times the average price in 2023 and 0.60 times
   in 2026, when 14% of them paid $0.
   *So what:* value an Alberta solar project on midday prices, not on the average price.
5. **One low bid pulls down Ontario's LT2 energy average; most winners bid higher.** Dunns
   Valley Solar (200 MW) won at $71.74/MWh. Without it, the average rises from $88.84 to $92.12.
   10 of the 13 priced projects are above the average.
   *So what:* compare a Window 2 bid with projects of its own size. Solar of 100 MW or more
   averaged $82.97, smaller solar $96.00.

**How to read these numbers:** the Ontario price applies from about May 2030, when IESO expects
the projects to come into service, so the comparison shows today's signals and is not a forecast.
The 2023 average of $133.63 covers the full year (January–November 2023: $141.20); the percentage
changes compare the same months of both years. The battery spread is a ceiling (one cycle a day,
perfect foresight, no losses). Midday hours stand in for solar output, because this project has no
generation data. More in [Limitations](#5-limitations).

### What the contrast means for a developer

| | Ontario: win a contract | Alberta: sell to the market |
|---|---|---|
| How a project is paid | 20-year contract, at a price set by a competitive RFP | Hourly pool price, from $0 to $1,000/MWh |
| Energy price | **$88.84/MWh** (LT2e-1 average, 2026) | **$33.84/MWh** (2026, January–November), from $133.63 in 2023 |
| Battery storage | $563.48/MW-business day, or at most $402 per calendar day | A daily spread of at most $357 per MW with 4 hours of storage, $465 with 8 hours |
| Where the risk sits | Winning against other bids, then building on budget | The price level, the midday discount and a few very good days |
| What to watch | The Window 2 target and the prices of projects of the same size | New supply, the market redesign and load growth |

The storage figures show scale only. Contract obligations, operating reserve revenue and
battery costs are not in this data.

---

## 1. Ontario: IESO long-term procurements

The IESO (Ontario's system operator) buys new supply through competitive requests for
proposals (RFPs) and offers long-term contracts:
- **Energy stream** (LT2e): contract prices are in **$/MWh**.
- **Capacity stream** (LT2c, LT1, E-LT1): resources available at peak times are paid in
  **$/MW-business day**.

These two units can never be compared or averaged together. This project keeps them apart
throughout.

### LT2 Window 1: what was selected

Ontario's LT2 Window 1 selected **1,955 MW**: 915 MW solar (47%), 640 MW battery storage and
400 MW wind. One energy project did not sign its contract, so the energy stream contracted
**2.37 TWh against a 3.0 TWh target**. IESO will add the shortfall to Window 2.

![LT2 Window 1 contract capacity by technology](outputs/charts/png/01_lt2_mw_by_technology.png)

| Stream | Projects | Contract capacity | Expected production | Weighted average price |
|---|---:|---:|---:|---:|
| LT2e-1 Energy, all selected (Apr 2026) | 14 | 1,315.1 MW | 3.02 TWh/yr | $87.80/MWh (IESO overview) |
| LT2e-1 Energy, in final price table (May 2026) | 13 | 1,115.1 MW | 2.37 TWh/yr | **$88.84/MWh** |
| LT2c-1 Capacity (Jul 2026) | 3 (all battery storage) | 640.0 MW | n/a | **$563.48/MW-business day** |

**Why two energy rows?**
- IESO's April 2026 results listed 14 projects. The May 2026 table with prices lists 13:
  **Gichigami Wind Project** (200 MW) is missing.
- In July 2026, IESO said one selected proponent "did not execute their awarded Contract",
  leaving the energy target about 628 GWh short.
- IESO does not name the project. Gichigami is the only one missing, and the numbers match
  (3.0 TWh target − 2.37 TWh contracted = 0.63 TWh), so it is very likely Gichigami.

All 17 selected LT2 projects have at least 50% Indigenous participation. 10 of the 14
energy projects are in Northern Ontario (IESO Northwest and Northeast zones).

### LT2e-1 contract prices

![LT2e-1 contract price per project](outputs/charts/png/02_lt2e1_project_prices.png)

- IESO weights the energy average by expected annual production (MWh). We reproduce its
  published averages exactly ($88.84 overall, $86.71 solar, $94.95 wind).
- IESO reports that Window 1's weighted average price ($87.80/MWh, April figure) is **21%
  lower than the 2016 Large Renewable Procurement** and **73% lower than the Feed-in Tariff
  (FIT) program** for wind and solar.
- **One project moves the average most.** Without Dunns Valley Solar, the average is $92.12/MWh.
  The next largest effect is Northern Breeze Wind, the only wind project with a price: without
  it, the average is $86.71. The middle price is $94.50.
- **Size matters.** The four solar projects of 100 MW or more average $82.97/MWh ($87.89 without
  Dunns Valley). The eight smaller ones average $96.00.

### Battery storage across three procurements

![Battery storage capacity prices across IESO procurements](outputs/charts/png/03_storage_capacity_prices.png)

- Capacity prices for battery storage, weighted by contract MW, fell from E-LT1 (2023) to
  LT1 to LT2c-1 (2026).
- Our numbers reproduce IESO's statement that the LT2c-1 battery price is 36% below E-LT1 and
  16% below LT1.
- **The fall is not just an effect of bigger projects.** Large projects win at lower prices, and
  projects got larger. But among projects of 100 MW or more alone, the price still fell 33%:

| Storage price, $/MW-business day | E-LT1 (2023) | LT1 | LT2c-1 (2026) | Change |
|---|---:|---:|---:|---:|
| All storage projects | $881.09 | $672.32 | $563.48 | −36% |
| Projects of 100 MW or more | $840.52 | $658.84 | $563.48 | −33% |

- Each RFP has its own contract terms and rules, so this is a trend in winning bids, not a
  like-for-like cost index.

### Who wins, and where the next window is heading

| Share of contract MW | E-LT1 (2023) | LT1 | LT2e-1 (energy) | LT2c-1 (capacity) |
|---|---:|---:|---:|---:|
| At least 50% Indigenous participation | 34% | 64% | 100% | 100% |
| Northern Ontario (Northwest and Northeast zones) | 0% | 0% | 95% | 30% |
| Gas | 25% | 19% | 0% | 0% |
| *Median storage project* | *19 MW* | *175 MW* | *n/a* | *190 MW* |

- **A 50% Indigenous partnership is now the norm among winners.** Of the 35 partnered projects,
  24 are at exactly 50% and none is above 51%. A developer should agree on a partnership well
  before the RFP closes. IESO does not publish losing bids, so the data cannot show how much
  participation improved a bid's chances.
- **The energy stream went north:** 95% of its MW is in the Northwest and Northeast zones.
- **Neoen is the only developer name that won in three of the four procurements** (LT1, LT2e-1
  and LT2c-1, 620 MW). CarbonFree has the largest share of the energy stream (3 projects, 29% of
  the MW). Developers are matched by the names IESO prints, so these shares are minimums.
- **Window 2 starts with a gap to fill.** The 628 GWh missing from Window 1 equals about 327 MW
  of solar or 205 MW of wind, at the output per MW of the Window 1 projects.

---

## 2. Alberta: AESO pool prices, 2023–2026

Alberta has an energy-only market: generators earn the hourly **pool price**. That price is
capped at $1,000/MWh and has a floor of $0/MWh.

| Year | Average pool price | Change vs same period a year earlier | Hours at $0 | Hours above $500 | Average demand |
|---|---:|---:|---:|---:|---:|
| 2023 | $133.63/MWh | n/a | 47 | 606 | 9,851 MW |
| 2024 | $62.78/MWh | −53.0% | 376 | 195 | 10,112 MW |
| 2025 | $43.68/MWh | −30.4% | 713 | 138 | 10,316 MW |
| 2026 (Jan–Nov) | $33.84/MWh | −23.3% (vs Jan–Nov 2025: $44.11) | 927 | 85 | 10,490 MW |

Our 2023 and 2024 averages match AESO's published annual averages to the cent.

![Hours at $0 and above $500 per year](outputs/charts/png/05_aeso_price_extremes.png)

![Average pool price by hour of day](outputs/charts/png/06_aeso_hour_of_day.png)

- In every year, prices peak in the hours starting 17:00–19:00 and are lowest at 03:00.
- The daily shape has kept its evening peak while the overall level has fallen. In relative
  terms, the evening hours are worth more: 2.0 times the average in 2026, against 1.7 times in
  2023. In dollars they are worth less, as the battery section below shows.

### Why prices fell: not because of demand

![Average pool price at equal demand, 2023 and 2026](outputs/charts/png/08_same_demand.png)

- Average demand rose every year, which should push prices up. To set demand aside, this chart
  compares only hours with the same demand: the 2026 price is 83% lower, and lower at every
  demand level.
- The result is the same with demand steps of 100 or 500 MW.
- So the cause is on the supply side: for example new capacity, fuel prices or the way
  generators offer their power. This project has no supply data and cannot say which.

### What a battery can earn from daily price swings

![Average daily price spread per MW, 2023 to 2026](outputs/charts/png/07_battery_spread.png)

| January–November | 2023 | 2024 | 2025 | 2026 |
|---|---:|---:|---:|---:|
| Daily spread with 4 hours of storage, per MW | $1,246 | $605 | $506 | $357 |
| Daily spread with 8 hours of storage, per MW | $1,840 | $824 | $634 | $465 |
| Share of the 4-hour spread earned in the best 10% of days | 26% | 46% | 52% | 57% |
| Days with a 4-hour spread below $100 per MW | 4% | 17% | 22% | 37% |

- **A higher ratio is not more money.** Evening hours were worth $103/MWh more than the average
  hour in 2023, and $35/MWh more in 2026 (January–November of both years).
- **The value sits in fewer days.** A project that relies on it should be tested on a year
  without its best days.

### The midday discount, and $0 hours that come in blocks

![Price by hour of day relative to the average, April to September](outputs/charts/png/09_midday_discount.png)

| | 2023 | 2024 | 2025 | 2026 (Jan–Nov) |
|---|---:|---:|---:|---:|
| Midday price ÷ average price, April–September | 1.03 | 0.78 | 0.64 | 0.60 |
| Midday hours that paid $0, April–September | 0.2% | 5.5% | 6.2% | 13.8% |
| Share of $0 hours in blocks of 6 hours or more | 13% | 63% | 59% | 60% |
| Days with at least one $0 hour | 5% | 20% | 37% | 47% |

- The longest block lasted 34 hours in 2026. A four-hour battery cannot carry power past it.
- Midday (10:00 to 16:00) is a stand-in for solar output. The result holds for 9:00 to 17:00
  and for 11:00 to 15:00.

![Average price by month and hour of day, 2023 and 2026](outputs/charts/png/10_month_hour_heatmap.png)

- The dearest 1% of hours held 7% of the year's value in 2023 and 23% in 2026: missing a few
  days now costs a generator much more of its year.

---

## 3. Market context

| Topic | Status | Source |
|---|---|---|
| **IESO LT2 program** | Several windows targeting 14 TWh of energy and 1,600 MW of capacity in total, on 20-year contracts. Ontario's demand could grow by as much as 90% by 2050 (IESO). | IESO LT2 Window 1 overview, April 2026 |
| **LT2 Window 2** | Final RFP and contracts expected **Q1 2027**, proposals Q2/Q3 2027, contract awards Q1 2028, commercial operation 2032. IESO calls these "approximate and subject to change". First window open to repowered facilities. Preliminary energy target 1–3 TWh, raised to cover the Window 1 shortfall. | IESO, LT2 Window 2 community engagement, July 8, 2026 |
| **Alberta market redesign (REM)** | AESO's Restructured Energy Market: "Mid-2027: Implementation ... begins". Adds **locational marginal pricing** (prices vary by location) and an enhanced day-ahead market for operating reserves. Full go-live date: **to verify**. | AESO REM overview and final design (August 2025) |
| **Alberta Time** | Since November 1, 2026 Alberta stays on UTC−6 all year (no more fall-back hour). The pipeline handles this. | Government of Alberta; IANA tzdata 2026f |
| **Federal Clean Technology ITC** | Refundable investment tax credit of **up to 30%** for eligible property (including solar, wind and fixed-location energy storage) available for use until the end of 2033. 10 points lower if the labour requirements are not met. | Canada Revenue Agency |
| **Federal Clean Electricity ITC** | Refundable credit of **up to 15%** of the capital cost of eligible clean electricity property. Available since **Bill C-15 received Royal Assent on March 26, 2026**. | Canada Revenue Agency |

Full references, with URLs and access dates, are in [data/SOURCES.md](data/SOURCES.md).

---

## 4. Data and method

### Sources
- **IESO results** (6 PDFs): LT2e-1 April and May 2026, LT2c-1 July 2026, the LT2 Window 1
  overview, the LT1 results table and the E-LT1 results (2023).
- **AESO** Energy Trading System, *Historical Pool Price* report: 34,319 hourly prices and
  Alberta Internal Load (demand), January 2023 to November 2026.

The raw files are committed in `data/raw/` and never edited. Every file is listed in
[data/SOURCES.md](data/SOURCES.md).

### Pipeline

```
00_download_data.py   download raw files (skips files already present)
01_extract_ieso.py    read the tables out of the IESO PDFs
02_clean_ieso.py      clean, standardize and combine the IESO projects
03_clean_aeso.py      build a complete hourly timeline, then monthly and annual tables
03a_validate_data.py  15 checks that stop the rebuild before bad data reaches an output
03b_analyze_market.py the analysis: tables, key findings and their limits
04_build_excel.py     Excel workbook with live formulas
05_build_charts.py    PNG and interactive HTML charts
06_prepare_powerbi.py Power BI star schema, theme and expected values
07_build_powerbi_report.py  Power BI report as a project (PBIP): model, DAX measures, 3 pages
08_build_duckdb.py    DuckDB database and the SQL analysis queries
09_build_dashboard.py web dashboard (docs/index.html), published with GitHub Pages
```

### Things that needed care
- **PDF tables without vertical lines.** IESO's PDFs draw only horizontal rules, so standard
  table detection finds nothing. The script reads the column edges from the rule segments and
  rebuilds each table (`01_extract_ieso.py`).
- **Two price units and two weighting methods.**
  - Energy averages are weighted by expected MWh.
  - Capacity averages are weighted by contract MW. For E-LT1 this uses the higher of summer
    and winter capacity: only winter capacity reproduces IESO's $1,093.22 gas average.
  - The Excel workbook and the Power BI measure refuse to average across units.
- **Alberta time.** AESO labels hours by "hour ending" in local time:
  - In spring the hour HE02 does not exist.
  - In autumn the repeated hour appears as "02*".
  - Since November 2026 there is no autumn change at all.
  - The pipeline converts every label to an exact timestamp and keeps UTC as the unique key.
    Tests check every clock-change day.
- **Findings that check themselves.** Each sentence in the key findings is tied to a condition on
  the data. If new data no longer supports it, the rebuild stops instead of publishing it. The
  tests calculate the key numbers again in SQL and repeat the analysis with other choices.
- **Choices kept apart from code.** Hours, thresholds and validation limits are in
  [config.toml](config.toml).
- **Never invent data.** Missing hours stay empty, never filled in. Unclear facts are marked
  "to verify". A derived number (for example, a back-calculated price) is labelled as an
  estimate and is not stored in the dataset.

### Validation: published figures reproduced exactly

| Check | Our result | Published figure |
|---|---|---|
| LT2e-1 totals, April (14 projects) | 1,315.10 MW; 3,020,156.91 MWh | Same (IESO overview) |
| LT2e-1 weighted average price, May (13 projects) | $88.84/MWh (solar $86.71, wind $94.95) | Same (IESO results table) |
| LT2c-1 weighted average price | $563.48/MW-business day | Same |
| LT1 storage weighted average price | $672.32/MW-business day | Same |
| E-LT1 storage and gas weighted average prices | $881.09 and $1,093.22/MW-business day | Same |
| LT2c-1 storage price vs E-LT1 and LT1 | 36% and 16% lower | IESO: 36% and 16% lower |
| AESO annual average pool price 2023 and 2024 | $133.63 and $62.78/MWh | Same (AESO 2024 Annual Market Statistics) |

These checks run as automated tests: **206 `pytest` tests** cover the extraction, cleaning,
time handling, the analysis, the Excel formulas, the charts, the dashboard, the Power BI tables
and the Power BI report. A separate gate (`03a_validate_data.py`) runs on every rebuild and
writes [VALIDATION_REPORT.md](data/processed/VALIDATION_REPORT.md).

### Power BI report

The report is written as code by `07_build_powerbi_report.py`, as a Power BI Project (PBIP):
the data model in TMDL and the pages in PBIR, both plain text. It was opened in Power BI
Desktop (November 2026) and every measure was checked against
[EXPECTED_VALUES.md](powerbi/EXPECTED_VALUES.md): all values match.

| Ontario procurement (LT2e-1 selected) | Battery storage prices | Alberta pool price (2026 selected) |
|---|---|---|
| ![Ontario procurement page](powerbi/screenshots/page1.png) | ![Battery storage page](powerbi/screenshots/page2.png) | ![Alberta pool price page](powerbi/screenshots/page3.png) |

To open it: [powerbi/Ontario_Alberta_Power_Price_Analyzer.pbip](powerbi/Ontario_Alberta_Power_Price_Analyzer.pbip)
→ **Home → Refresh** (the data loads from this repository on GitHub). Details in
[POWER_BI_GUIDE.md](powerbi/POWER_BI_GUIDE.md).

### SQL analysis (DuckDB)

`08_build_duckdb.py` also loads the processed tables into a DuckDB database (`data/tracker.duckdb`, a SQL database in a single file, rebuilt on every run). Five market questions are answered in SQL. Each query is in [sql/](sql/) and its result in [sql/results/](sql/results/); tests check every result against the figures validated above.

**1. What is the weighted average contract price in each procurement, by technology?** Within each procurement, solar was cheaper than wind (LT2e-1) and battery storage cheaper than gas (E-LT1 and LT1).

<details><summary>Query (<code>sql/q1_weighted_price_by_technology.sql</code>)</summary>

```sql
-- Question: what is the weighted average contract price in each procurement, by technology?
-- IESO weights energy prices ($/MWh) by expected annual production (MWh) and capacity
-- prices ($/MW-business day) by contract capacity (MW). The two units are never mixed.
-- Projects without a price (Gichigami Wind, absent from the LT2e-1 price table) are left out.
SELECT
    procurement,
    technology,
    price_unit,
    COUNT(*) AS projects,
    CASE WHEN price_unit = '$/MWh' THEN 'expected MWh' ELSE 'contract MW' END AS weighted_by,
    ROUND(SUM(price * price_weight) / SUM(price_weight), 2) AS weighted_avg_price
FROM (
    SELECT
        *,
        CASE
            WHEN price_unit = '$/MWh' THEN expected_annual_production_mwh
            ELSE contract_capacity_mw
        END AS price_weight
    FROM ieso_projects
    WHERE price IS NOT NULL
)
GROUP BY procurement, round_order, technology, price_unit
ORDER BY round_order, technology;
```

</details>

| Procurement | Technology | Price unit | Projects | Weighted by | Weighted avg price |
|---|---|---|---|---|---|
| E-LT1 | Battery Storage | $/MW-business day | 15 | contract MW | 881.09 |
| E-LT1 | Gas | $/MW-business day | 2 | contract MW | 1,093.22 |
| LT1 | Battery Storage | $/MW-business day | 10 | contract MW | 672.32 |
| LT1 | Gas | $/MW-business day | 2 | contract MW | 1,679.52 |
| LT1 | Other | $/MW-business day | 1 | contract MW | 2,380.0 |
| LT2e-1 | Solar | $/MWh | 12 | expected MWh | 86.71 |
| LT2e-1 | Wind | $/MWh | 1 | expected MWh | 94.95 |
| LT2c-1 | Battery Storage | $/MW-business day | 3 | contract MW | 563.48 |

**2. How has the price of battery storage capacity changed from one procurement to the next?** Each round was cheaper than the one before: −23.7% from E-LT1 to LT1, then −16.2% to LT2c-1, or −36.0% in all.

<details><summary>Query (<code>sql/q2_storage_price_trend.sql</code>)</summary>

```sql
-- Question: how has the price of battery storage capacity changed from one procurement to the next?
-- Prices are in $/MW-business day, weighted by contract capacity (MW), as IESO does.
WITH by_round AS (
    SELECT
        procurement,
        round_order,
        COUNT(*) AS projects,
        SUM(contract_capacity_mw) AS contract_mw,
        SUM(price * contract_capacity_mw) / SUM(contract_capacity_mw) AS avg_price
    FROM ieso_projects
    WHERE technology = 'Battery Storage' AND price IS NOT NULL
    GROUP BY procurement, round_order
)
SELECT
    procurement,
    projects,
    ROUND(contract_mw, 1) AS contract_mw,
    ROUND(avg_price, 2) AS weighted_avg_price,
    ROUND(100 * (avg_price / LAG(avg_price) OVER (ORDER BY round_order) - 1), 1)
        AS change_vs_previous_round_pct,
    ROUND(100 * (avg_price / FIRST_VALUE(avg_price) OVER (ORDER BY round_order) - 1), 1)
        AS change_vs_e_lt1_pct
FROM by_round
ORDER BY round_order;
```

</details>

| Procurement | Projects | Contract MW | Weighted avg price ($/MW-business day) | Change vs previous round (%) | Change vs E-LT1 (%) |
|---|---|---|---|---|---|
| E-LT1 | 15 | 881.7 | 881.09 | n/a | 0.0 |
| LT1 | 10 | 1,784.2 | 672.32 | −23.7 | −23.7 |
| LT2c-1 | 3 | 640.0 | 563.48 | −16.2 | −36.0 |

**3. How many hours a year does Alberta's pool price sit at $0, or rise above $500/MWh?** Hours at $0 rose from 0.5% of the year to 11.6%, while hours above $500 fell from 6.9% to 1.1%.

<details><summary>Query (<code>sql/q3_extreme_price_hours.sql</code>)</summary>

```sql
-- Question: how many hours a year does Alberta's pool price sit at $0, or rise above $500/MWh?
-- The price floor is $0/MWh, so "at $0" means a price of $0 or less. 2026 covers January to November.
SELECT
    YEAR(date) AS year,
    STRFTIME(MIN(date), '%b') || '–' || STRFTIME(MAX(date), '%b') AS months,
    COUNT(*) AS hours,
    COUNT(*) FILTER (WHERE pool_price_cad_mwh <= 0) AS hours_at_0,
    ROUND(100 * COUNT(*) FILTER (WHERE pool_price_cad_mwh <= 0) / COUNT(*), 1) AS share_at_0_pct,
    COUNT(*) FILTER (WHERE pool_price_cad_mwh > 500) AS hours_above_500,
    ROUND(100 * COUNT(*) FILTER (WHERE pool_price_cad_mwh > 500) / COUNT(*), 1)
        AS share_above_500_pct
FROM aeso_hourly
GROUP BY YEAR(date)
ORDER BY year;
```

</details>

| Year | Months | Hours | Hours at $0 | Share at $0 (%) | Hours above $500 | Share above $500 (%) |
|---|---|---|---|---|---|---|
| 2023 | Jan–Dec | 8,760 | 47 | 0.5 | 606 | 6.9 |
| 2024 | Jan–Dec | 8,784 | 376 | 4.3 | 195 | 2.2 |
| 2025 | Jan–Dec | 8,760 | 713 | 8.1 | 138 | 1.6 |
| 2026 | Jan–Nov | 8,015 | 927 | 11.6 | 85 | 1.1 |

**4. How much more are evening hours worth than the average hour, and is the gap changing?** Evening hours (beginning 17:00 to 20:00) were worth 1.7 to 2.1 times the average hour. The most expensive hour moved from 17:00 to 19:00, and 03:00 was always the cheapest.

<details><summary>Query (<code>sql/q4_evening_premium.sql</code>)</summary>

```sql
-- Question: how much more are evening hours worth than the average hour, and is the gap changing?
-- Evening = hours beginning 17:00 to 20:00, Alberta time. The hour is read from the local
-- timestamp (for example "2023-01-01 17:00:00-07:00" -> 17).
WITH hourly AS (
    SELECT
        YEAR(date) AS year,
        CAST(SUBSTR(datetime, 12, 2) AS INTEGER) AS hour_beginning,
        pool_price_cad_mwh AS price
    FROM aeso_hourly
),
by_hour AS (
    SELECT year, hour_beginning, AVG(price) AS avg_price
    FROM hourly
    GROUP BY year, hour_beginning
)
SELECT
    h.year,
    ROUND(AVG(h.price), 2) AS avg_price,
    ROUND(AVG(h.price) FILTER (WHERE h.hour_beginning BETWEEN 17 AND 20), 2) AS evening_avg_price,
    ROUND(AVG(h.price) FILTER (WHERE h.hour_beginning BETWEEN 17 AND 20) / AVG(h.price), 1)
        AS evening_to_average_ratio,
    (SELECT ARG_MAX(b.hour_beginning, b.avg_price) FROM by_hour b WHERE b.year = h.year)
        AS most_expensive_hour,
    (SELECT ARG_MIN(b.hour_beginning, b.avg_price) FROM by_hour b WHERE b.year = h.year)
        AS cheapest_hour
FROM hourly h
GROUP BY h.year
ORDER BY h.year;
```

</details>

| Year | Avg price ($/MWh) | Evening avg price ($/MWh) | Evening ÷ average | Most expensive hour (beginning) | Cheapest hour (beginning) |
|---|---|---|---|---|---|
| 2023 | 133.63 | 228.89 | 1.7 | 17 | 3 |
| 2024 | 62.78 | 112.37 | 1.8 | 18 | 3 |
| 2025 | 43.68 | 92.32 | 2.1 | 19 | 3 |
| 2026 | 33.84 | 68.71 | 2.0 | 19 | 3 |

**5. Did Alberta's pool price fall while demand grew?** Yes. The average price fell every year (−53.0%, −30.4%, −23.3%) while average demand grew by 2.0% to 2.8% a year.

<details><summary>Query (<code>sql/q5_price_vs_demand.sql</code>)</summary>

```sql
-- Question: did Alberta's pool price fall while demand grew?
-- Each year is compared with the same months of the year before, so 2026 (January to
-- November) is compared with January to November 2025, not with the whole of 2025.
WITH hourly AS (
    SELECT
        YEAR(date) AS year,
        MONTH(date) AS month,
        pool_price_cad_mwh AS price,
        ail_demand_mw AS demand
    FROM aeso_hourly
),
yearly AS (
    SELECT year, MAX(month) AS last_month, AVG(price) AS avg_price, AVG(demand) AS avg_demand
    FROM hourly
    GROUP BY year
),
year_before AS (
    -- the previous year, cut to the months the current year covers
    SELECT y.year, AVG(h.price) AS avg_price, AVG(h.demand) AS avg_demand
    FROM yearly y
    JOIN hourly h ON h.year = y.year - 1 AND h.month <= y.last_month
    GROUP BY y.year
)
SELECT
    y.year,
    ROUND(y.avg_price, 2) AS avg_price,
    ROUND(b.avg_price, 2) AS same_months_year_before_price,
    ROUND(100 * (y.avg_price / b.avg_price - 1), 1) AS price_change_pct,
    CAST(ROUND(y.avg_demand) AS INTEGER) AS avg_demand_mw,
    ROUND(100 * (y.avg_demand / b.avg_demand - 1), 1) AS demand_change_pct
FROM yearly y
LEFT JOIN year_before b USING (year)
ORDER BY y.year;
```

</details>

| Year | Avg price ($/MWh) | Same months, year before ($/MWh) | Price change (%) | Avg demand (MW) | Demand change (%) |
|---|---|---|---|---|---|
| 2023 | 133.63 | n/a | n/a | 9,851 | n/a |
| 2024 | 62.78 | 133.63 | −53.0 | 10,112 | 2.7 |
| 2025 | 43.68 | 62.78 | −30.4 | 10,316 | 2.0 |
| 2026 | 33.84 | 44.11 | −23.3 | 10,490 | 2.8 |

---

## 5. Limitations

- **The two prices apply to different years.** IESO expects the LT2e-1 projects in service from
  May 2030, on 20-year contracts. Alberta's prices are those of 2023 to 2026. This data does
  not show what Alberta's price will be in 2030. Prices are not adjusted for inflation.
- **No generation data, so no capture price.** The midday price is a stand-in for what solar
  earns. A true solar or wind capture price needs hourly output by fuel type.
- **The battery spread is a ceiling.** It assumes one cycle a day, perfect knowledge of prices
  and no losses, and leaves out operating reserve revenue. The Ontario figure per calendar day
  counts every weekday as a business day, so it is a maximum too.
- **Only winners are visible.** IESO does not publish losing bids, so the data cannot show win
  rates. LT2e-1 has 13 prices: a small sample.
- **Gichigami Wind:** "very likely" the project that did not sign. That is our inference;
  IESO does not name it.
- **Storage technology:** IESO's storage tables do not name the technology. All storage
  projects are classified as battery storage; for 3 E-LT1 projects whose names do not say
  so, this is an assumption (to verify).
- **2026 is a partial year** (January–November). Year-on-year comparisons for 2026 use the
  same months of 2025.
- **Different contracts:** prices from different RFPs reflect different contract terms, so
  compare them with care.
- **No forecasts:** this project describes published results and past prices. It does not
  forecast prices or model project revenues.

---

## 6. Roadmap

The analyzer covers two markets from published files, refreshed by hand. The next steps
make the data fresher, explain the price trends rather than only describe them, and widen
the coverage to more provinces.

**Fresher data**
- **Monthly automatic refresh:** a scheduled GitHub Actions workflow downloads the latest
  AESO prices, rebuilds every output and runs the tests. The analyzer stays current, and a
  failed check stops a faulty update from being published.
- **Live AESO data through its API:** reading prices from AESO's public API instead of the
  historical report removes the download step and allows updates more often than monthly.
- **App with on-demand refresh:** a small app fetches the latest AESO prices when the user
  asks and updates the charts, with no need to run the pipeline locally.

**Deeper analysis**
- **Supply-side data:** AESO generation by fuel type and AESO's connection project list
  show how much wind, solar and storage has come online and how much is still waiting to
  connect. They test how far new supply explains the fall in Alberta pool prices.

**Wider coverage**
- **Hydro-Québec and BC Hydro procurements:** adding their calls for tenders and calls for
  power allows the same price and technology comparisons across Ontario, Quebec and
  British Columbia.
- **Map of procured project locations:** placing each project by municipality and zone
  shows where new capacity is being built and how it is spread across Ontario's
  electrical zones.

---

## 7. Outputs

| Output | Where | Open with |
|---|---|---|
| Clean datasets | [data/processed/](data/processed/) (`ieso_lt2_projects.csv`, `ieso_lt1_elt1_projects.csv`, `aeso_pool_price_*.csv`) | Excel, any CSV tool |
| Data-quality reports | [DATA_QUALITY_IESO.md](data/processed/DATA_QUALITY_IESO.md), [DATA_QUALITY_AESO.md](data/processed/DATA_QUALITY_AESO.md) | Any Markdown viewer |
| Analysis | [data/processed/analysis/](data/processed/analysis/): 13 tables and `key_findings.json` (text and numbers) | Excel, any CSV tool |
| Excel workbook | [outputs/excel/Ontario_Alberta_Power_Price_Analyzer.xlsx](outputs/excel/Ontario_Alberta_Power_Price_Analyzer.xlsx): key findings, summary, project tables, pivot by technology, AESO monthly, sources | Excel |
| Charts | [outputs/charts/png/](outputs/charts/png/) (static), [outputs/charts/html/](outputs/charts/html/) (interactive) | Image viewer, browser |
| Power BI | [Ontario_Alberta_Power_Price_Analyzer.pbip](powerbi/Ontario_Alberta_Power_Price_Analyzer.pbip): the 3-page report; [powerbi/tables/](powerbi/tables/): star-schema tables; [POWER_BI_GUIDE.md](powerbi/POWER_BI_GUIDE.md) (DAX measures); [EXPECTED_VALUES.md](powerbi/EXPECTED_VALUES.md); [screenshots](powerbi/screenshots/) | Power BI Desktop |
| SQL | [sql/](sql/): 5 analysis queries; [sql/results/](sql/results/): their results; `data/tracker.duckdb` (built locally) | DuckDB, any SQL tool |
| Web dashboard | [docs/index.html](docs/index.html), published at [the dashboard link](https://surajsonule.github.io/ontario-alberta-power-price-analyzer/): key findings and filterable charts, data inside the page | Any browser |

---

## 8. How to run

Requirements: Python 3.11 or later and Git. The commands are for Windows PowerShell.

```powershell
git clone https://github.com/surajsonule/ontario-alberta-power-price-analyzer.git
cd ontario-alberta-power-price-analyzer
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt

python run_all.py      # rebuild all processed data and outputs from data/raw/
pytest                 # run the 206 data-quality tests
python run_all.py --test   # both in one step
```

The raw data is already in the repository, so no download is needed.
`python run_all.py --download` first fetches any raw file that is missing (it skips existing
ones); note that `ieso.ca` may be unreachable from outside Canada.

Rebuilding unchanged data gives byte-identical outputs, so `git status` shows only real
changes.

---

## 9. Project structure

```
data/raw/            original files, never edited (ieso/, aeso/)
config.toml          analysis choices and validation limits
data/processed/      clean CSVs, data-quality reports and analysis/ tables
data/SOURCES.md      every source: URL, publisher, date accessed
scripts/             numbered pipeline scripts (00 to 09)
notebooks/           exploration notebooks
tests/               pytest data-quality tests
outputs/excel/       Excel workbook
outputs/charts/      PNG and HTML charts
powerbi/             Power BI report (.pbip), tables, theme, guide and screenshots
sql/                 SQL analysis queries (DuckDB) and their results
docs/                web dashboard (one page, published with GitHub Pages)
run_all.py           rebuilds everything in order
```

Built with pandas, pdfplumber, openpyxl, matplotlib, plotly and pytest. Code style is
checked with Ruff.

---

## 10. Licence and data terms

- **Code** (scripts, tests, notebooks): MIT licence, see [LICENSE](LICENSE).
- **Data**: the files in `data/raw/`, and data derived from them, belong to their
  publishers and are **not** covered by the MIT licence. They are reproduced unmodified for
  non-commercial, educational use under the IESO and AESO website terms. Required copyright
  notices: [DATA_NOTICE.md](DATA_NOTICE.md).

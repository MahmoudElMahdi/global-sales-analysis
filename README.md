# Global Sales Analysis — Multi-Currency Executive Power BI Solution

[![Launch Live Interactive Dashboard](https://img.shields.io/badge/Launch_Live_Interactive_Dashboard-Power_BI_Service-2E6B6E?style=for-the-badge&logo=powerbi&logoColor=white)](https://app.powerbi.com/view?r=eyJrIjoiNTY4YmZmYTEtYjFjOS00YTYwLTkxZWMtMmE2MTMzZmM5Nzc4IiwidCI6IjFjMDczMzM0LWM0M2QtNGY2NC1hZjY1LWI3MmM2Y2UwMGI0MCJ9)

![Power BI](https://img.shields.io/badge/Power_BI-PBIP_%2F_TMDL-F2C811?style=flat-square&logo=powerbi&logoColor=black)
![DAX](https://img.shields.io/badge/DAX-Time_Intelligence_%26_Calc_Groups-2E6B6E?style=flat-square)
![Power Query](https://img.shields.io/badge/Power_Query_(M)-Live_ECB_FX_ETL-1E293B?style=flat-square)
![Data Modeling](https://img.shields.io/badge/Architecture-Star_Schema-0F766E?style=flat-square)
![Multi-Currency](https://img.shields.io/badge/Multi--Currency-Dynamic_FX_(6_Currencies)-334155?style=flat-square)
![Security](https://img.shields.io/badge/Governance-Row--Level_Security_(6_Roles)-475569?style=flat-square)

> **End-to-end Business Intelligence solution unifying €25.41M in multi-currency global e-commerce revenue (60,339 units across 6 countries and 27,600 orders) into an executive-ready Power BI platform with live European Central Bank (ECB) exchange-rate normalization, custom report-page tooltips, Calculation Groups, and regional Row-Level Security (RLS).**

---

## Executive Dashboard Preview

### 1. Global Sales Overview & Interactive Country Tooltip
*Dynamic currency switcher (`AUD`, `CAD`, `DEM`, `EUR`, `GBP`, `USD`), regional map with custom report-page tooltip (actual vs. target gauge, YoY trajectory, and country revenue), and color-level profitability matrix.*

![Global Sales Analysis — Overview Dashboard](assets/screenshots/2.png)

![Global Sales Analysis — Custom Report-Page Tooltip (Canada)](assets/screenshots/1.jpg)

### 2. Top Selling Products & Daily Demand Velocity
*SKU-level revenue and volume breakdown paired with daily unit velocity tracking across the catalog.*

![Top Selling Products Page](assets/screenshots/3.png)

---

## Business Problem

Multinational retail and e-commerce leadership teams struggle to evaluate commercial performance when transactions are booked across fragmented local currencies (`USD`, `AUD`, `GBP`, `CAD`, `DEM`, `EUR`) and siloed regional territories. Without a unified semantic layer:
- **FX distortion** obscures true revenue contribution and cross-market YoY growth.
- **Volume-vs-value blind spots** hide the gap between high-frequency accessories and high-margin flagship bikes.
- **Regional governance** requires strict data isolation so country managers view only their assigned territories.

This project solves all three challenges in a version-controlled **Power BI Project (`.pbip` + TMDL)** architecture.

---

## Key Verified Findings (29 Dec 2010 – 28 Jan 2014)

All KPIs below are verified directly against the source dataset (`data/Data.xlsx`) and the Power BI Semantic Model (EUR-normalized via ECB spot rates):

| Metric | Verified Value | Analytical Context |
| :--- | :---: | :--- |
| **Total Revenue (EUR)** | **€25,409,876** (€25.41M) | Normalized from 6 local currencies via live ECB rates |
| **Gross Profit & Margin** | **€10.47M (41.19%)** | Strong unit economics led by Mountain bikes (45.87%) |
| **Total Units Sold** | **60,339** | Across **27,600** distinct orders (**18,479** active customers) |
| **Average Order Value (AOV)** | **€920.65** | Highest in UK (**€1,278.89**) & Germany (**€1,122.86**); lowest in Canada (**€436.66**) |
| **2013 Full-Year Surge** | **€14.49M (+188.65% YoY)** | Rebounded sharply from 2012 (€5.02M, -13.90% YoY); peaked in Dec 2013 (€1.67M) |
| **Fulfillment Reliability** | **99.995% On-Time** | Only **3 late shipments** out of 60,339 order lines (€7,952) |
| **Top Country & Region** | **United States (€9.02M / 35.5%)** | **North America** leads (€10.49M / 41.3%), followed by **Europe** (€9.03M / 35.5%) and **Pacific** (€5.89M / 23.2%) |
| **Top Product Model** | **Mountain-200 (€7.03M / 27.7%)** | 3,552 units at **45.60% gross margin**; top SKU is *Mountain-200 Black, 46* (€1.22M) |

### Strategic Highlights
1. **Severe US Geographic Concentration Risk:** **Southwest** (€5.49M) and **Northwest** (€3.51M) generate **99.77%** of all US revenue, while Southeast (€11.8K), Northeast (€6.3K), and Central (€2.9K) contribute **< 0.1% combined**—representing a major untapped domestic expansion opportunity.
2. **High-Value European Markets (DACH & UK):** Europe accounts for **35.54%** of global revenue (€9.03M) with the **highest Average Order Values globally** (UK €1,278.89, Germany €1,122.86, France €975.74), proving strong premium willingness-to-pay.
3. **The Volume-vs-Revenue Paradox:** Uncolored accessories (`NA` color) drive **47.93% of unit volume (28,919 units)** at an exceptional **62.60% gross margin**, yet contribute only **1.52% of revenue (€385.8K)**. Conversely, **Black (€7.64M)**, **Red (€6.46M)**, and **Silver (€4.50M)** bikes generate **73.2% of total revenue**.
4. **Canada AOV Gap:** Despite ranking #3 in order volume (7,620 units, 3,375 orders), Canada generates only **€1.47M (5.80%)** due to an AOV of **€436.66**—less than half the global average—driven by heavy accessory skew rather than bike conversions.

---

## Data Architecture & BI Engineering

![Star Schema Data Model](assets/screenshots/4.png)

### 1. Star Schema Semantic Model
- **Fact Table:** `factInternetSales` (60,339 active order lines after unpivoting 6 pivoted currency columns and filtering 59 NULL-currency rows from the 60,398 raw Excel records).
- **Dimensions:** `dimCustomer` (18,484 customers with engineered `Age` & `Age Buckets`), `dimProduct` (606 SKUs; 158 active), `dimSalesTerritory` (10 active regions across 6 countries), `Calender Table` (DAX `CALENDARAUTO()` marked as Date Table), and `Exchange Rates`.
- **Advanced Modeling Components:**
  - **Dedicated Measure Table (`#Measures`):** 27 explicit DAX measures covering revenue, YoY growth, late shipments, YTD/LY comparisons, dynamic titles, and KPI indicators.
  - **Calculation Group (`Time Intelligence`):** Reusable `YTD`, `MTD`, `PY`, and `YoY` calculation items built via Tabular Editor (`__TEdtr = 1`).
  - **Disconnected Parameter Tables:** `dimCurrency` (dynamic currency selector via `TREATAS`) and `Data Type` (toggles visuals between absolute currency values and `%` share via `SWITCH`).

### 2. Dynamic Multi-Currency FX Engine
1. **Live ECB Ingestion (Power Query):** `Exchange Rates` scrapes daily Euro reference spot rates directly from the [European Central Bank](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/index.en.html).
2. **Base-Currency Normalization:** During ETL, local transaction amounts (`USD`, `AUD`, `GBP`, `CAD`, `DEM`) are unpivoted and divided by their ECB spot rate into a unified `Sales Amount EUR` column.
3. **Interactive Display Conversion (DAX):** The `[Currency Conversion]` measure converts `Sales Amount EUR` on the fly into whichever currency the executive selects in the left-hand slicer using `TREATAS(VALUES(dimCurrency[CurrencyAlternateKey]), factInternetSales[Currency Code])`.

### 3. Row-Level Security (RLS) Governance
The semantic model implements **6 static regional RLS roles** filtering `dimSalesTerritory[SalesTerritoryCountry]`:
- `Australia`, `Canada`, `France`, `Germany`, `United Kingdom`, and `US` (`United States`).
- **Publishing Note:** Because Power BI *Publish to Web* does not support RLS-enabled datasets, an **RLS-free public build** is deployed for the live interactive portfolio link above, while the full 6-role RLS definitions are preserved in `powerbi/Global Sales.SemanticModel/definition/roles/`.

---

## Actionable Business Recommendations

1. **Expand Underpenetrated US East & Central Markets:** Reallocate digital acquisition budget toward **US Southeast, Northeast, and Central** territories (currently < €21K combined vs. €9.00M on the West Coast).
2. **Launch Bike-to-Accessory Bundling in Canada:** Address Canada's €436.66 AOV by bundling high-margin accessories (*Water Bottle - 30 oz.*, *Sport-100 Helmets* — 62.6% margin) with mid-tier *Road-250* and *Mountain-200* bikes.
3. **Prioritize Mountain-200 & DACH/UK Premium Inventory:** Protect stock availability for the **Mountain-200** line (€7.03M, 45.6% margin) ahead of Q4 seasonal peaks (Dec 2013 reached €1.67M), focusing on **UK** and **Germany** where AOV exceeds €1,100.
4. **Harden FX & Data Governance:** Replace the legacy `DEM` fallback rate (`1.0` in ECB lookup, affecting 76 German orders / €237.8K) with the official historical fixed conversion peg (`1.95583 DEM = 1 EUR`) and transition from static spot rates to a historical daily FX table (`OrderDate × CurrencyCode`) for audit-grade financial reporting.

---

## Repository Structure

```text
global-sales-analysis/
├── README.md                                  # Executive overview & project documentation
├── .gitignore                                 # Ignores Power BI local cache (*.abf, localSettings.json)
├── assets/
│   └── screenshots/                           # High-res dashboard & data model visuals
│       ├── 1.jpg                              # Overview with interactive Canada tooltip
│       ├── 2.png                              # Global Sales Overview page
│       ├── 3.png                              # Top Selling Products page
│       └── 4.png                              # Star Schema Data Model view
├── data/
│   └── Data.xlsx                              # Source Excel workbook (5 tables, 60,398 raw fact rows)
├── docs/
│   ├── executive_report.md                    # Deep-dive analytical & strategic stakeholder report
│   └── dax_and_data_model.md                  # Full DAX measure catalog, M ETL logic & RLS spec
├── powerbi/
│   ├── Global Sales.pbip                      # Power BI Project entry point (Git-friendly)
│   ├── Global Sales.pbix                      # Standalone Power BI Desktop binary
│   ├── Global Sales.Report/                   # PBIR report definitions, pages & bookmarks
│   └── Global Sales.SemanticModel/            # TMDL semantic model, measures, calc groups & RLS
└── presentation/
    ├── Global_Sales_Executive_Deck.pptx       # 9-slide executive stakeholder presentation (16:9)
    └── build_deck.py                          # Reproducible python-pptx generator script
```

---

## Deep-Dive Deliverables

- **[Executive Business Report](docs/executive_report.md)** — Full regional, product/color, YoY trend, currency exposure, and strategic risk/opportunity analysis.
- **[DAX & Data Model Documentation](docs/dax_and_data_model.md)** — Complete catalog of all 27 DAX measures, Time Intelligence Calculation Group, Power Query M pipeline, and RLS role definitions.
- **[Executive Slide Deck (PPTX)](presentation/Global_Sales_Executive_Deck.pptx)** — Widescreen 16:9 stakeholder presentation styled in the dashboard's teal/slate corporate palette.

---

## How to Run Locally

1. **Clone the repository:**
   ```bash
   git clone https://github.com/MahmoudElMahdi/global-sales-analysis.git
   cd global-sales-analysis
   ```
2. **Open in Power BI Desktop (May 2024+ recommended for PBIP/TMDL):**
   - Open `powerbi/Global Sales.pbip` (recommended for source-controlled development) or `powerbi/Global Sales.pbix`.
3. **Point the Power Query `Source` parameter to your local dataset:**
   - In Power BI Desktop, go to **Home → Transform data → Edit parameters**.
   - Update the `Source` parameter to the absolute path of `data/Data.xlsx` on your machine.
   - Click **Refresh** (requires internet access to fetch live Euro reference rates from the ECB website).
4. **Test Row-Level Security (RLS):**
   - Navigate to **Modeling → View as** and select any of the 6 country roles (`Australia`, `Canada`, `France`, `Germany`, `United Kingdom`, `US`) to verify territory isolation.

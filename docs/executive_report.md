# Global Sales Analysis — Executive Business & Analytical Report

**Prepared by:** Business Intelligence & Analytics  
**Reporting Period:** 29 December 2010 – 28 January 2014 (3 Full Calendar Years: 2011–2013 + Jan 2014 partial)  
**Reporting Currency:** Euro (€ / EUR), dynamically normalized from 6 local currencies via European Central Bank (ECB) reference rates  
**Live Interactive Dashboard:** [Launch in Power BI Service](https://app.powerbi.com/view?r=eyJrIjoiNTY4YmZmYTEtYjFjOS00YTYwLTkxZWMtMmE2MTMzZmM5Nzc4IiwidCI6IjFjMDczMzM0LWM0M2QtNGY2NC1hZjY1LWI3MmM2Y2UwMGI0MCJ9)

---

## 1. Executive Summary

Between December 2010 and January 2014, global direct-to-consumer internet sales reached **€25,409,876** across **60,339 units sold**, **27,600 distinct orders**, and **18,479 active customers** in six core markets (United States, Australia, United Kingdom, Germany, France, and Canada). Overall gross profit totaled **€10.47M**, representing a healthy **41.19% gross margin** with near-perfect logistics execution (**99.995% on-time delivery**, only 3 late shipments).

After a **-13.90% revenue contraction in 2012** (€5.02M vs. €5.83M in 2011) driven by product mix shifts, commercial performance inflected dramatically in **2013**, surging **+188.65% YoY to €14.49M** (52,801 units) and peaking in **December 2013 at €1.67M**.

However, deeper regional and product diagnostics reveal four structural priorities for leadership:
1. **Extreme US regional concentration:** 99.77% of US revenue originates from just two western territories (Southwest & Northwest), leaving the East Coast and Central US virtually untapped.
2. **Canada monetization gap:** Canada ranks #3 in unit volume (7,620 units) but #6 in revenue (€1.47M) due to an Average Order Value (AOV) of **€436.66**—less than half the global average (€920.65).
3. **Portfolio concentration in Mountain-200:** A single product family (*Mountain-200*) accounts for **27.65% of total revenue (€7.03M)** and **45.60% gross margin**.
4. **FX & data governance opportunities:** 55.54% of EUR-normalized revenue is exposed to USD fluctuations, and 76 legacy German transactions booked in Deutsche Marks (`DEM`) require a historical fixed-peg adjustment for audit-grade financial reporting.

---

## 2. Core Financial & Operational KPIs

| KPI | Verified Figure | Notes |
| :--- | :---: | :--- |
| **Total Sales Revenue (EUR)** | **€25,409,876** | Normalized via ECB spot rates (`AUD 1.54`, `CAD 1.3801`, `GBP 0.8748`, `USD 1.0412`, `DEM/EUR 1.0`) |
| **Total Product Cost (EUR)** | **€14,943,892** | Standard product cost normalized to EUR |
| **Gross Profit (EUR)** | **€10,466,117** | **41.19%** blended gross margin |
| **Total Units / Order Lines** | **60,339** | Filtered from 60,398 raw rows (59 NULL-currency records excluded in ETL) |
| **Distinct Sales Orders** | **27,600** | Average **2.19 items per order** |
| **Active Customers** | **18,479** | 99.97% activation of the 18,484 customer master records |
| **Active Sold SKUs** | **158** | Out of 606 total catalog SKUs in `dimProduct` (26.1% catalog utilization) |
| **Average Order Value (AOV)** | **€920.65** | €421.12 average revenue per unit |
| **On-Time Delivery Rate** | **99.995%** | Only **3 late shipments** (`ShipDate > DueDate`), totaling €7,952 |

---

## 3. Temporal & YoY Growth Analysis

| Calendar Year | Revenue (EUR) | Gross Profit (EUR) | Gross Margin | Units Sold | Distinct Orders | YoY Revenue Growth |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **2010** *(Dec 29–31)* | €31,217 | €12,736 | 40.80% | 13 | 13 | — |
| **2011** *(Full Year)* | €5,829,218 | €2,341,219 | 40.16% | 2,158 | 2,158 | *Baseline Full Year* |
| **2012** *(Full Year)* | €5,018,849 | €2,082,527 | 41.49% | 3,397 | 3,269 | **-13.90%** |
| **2013** *(Full Year)* | **€14,486,840** | **€6,005,093** | **41.45%** | **52,801** | **21,289** | **+188.65%** |
| **2014** *(Jan 1–28)* | €43,887 | €24,542 | 55.92% | 1,970 | 871 | *Partial Month (Accessories Only)* |

### Key Trend Insights
- **2012 Volume vs. Value Divergence:** In 2012, unit volume rose **+57.4%** (2,158 → 3,397 units), yet revenue fell **-13.90%**. Lower-priced bike models entered the mix, reducing average revenue per unit from €2,701 (2011) to €1,477 (2012), while gross margin actually improved by +133 bps (40.16% → 41.49%).
- **2013 Inflection & Seasonality:** 2013 accounted for **57.0% of all cumulative revenue** and **87.5% of all units sold**, driven by the launch of high-velocity accessories alongside surging bike demand. Monthly revenue climbed steadily from **€694K in February 2013** to a peak of **€1.67M in December 2013** (5,520 units), confirming strong Q4 holiday seasonality.
- **Note on Dashboard Overall YoY Card (`0.17%`):** The DAX measure `[% Sales YoY Growth]` uses `PARALLELPERIOD('Calender Table'[Date], -12, MONTH)`. When evaluated across the unfiltered multi-year span ending in partial January 2014, the trailing-12-month delta nets to `+0.17%`. Filtering to **2013** isolates the true full-year **+188.65%** expansion.

---

## 4. Regional & Country Performance Breakdown

### Territory Group Summary
| Region Group | Revenue (EUR) | Revenue Share | Gross Profit (EUR) | Units Sold | Distinct Orders |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **North America** | **€10,491,762** | **41.29%** | €4,364,187 | 28,964 | 12,942 |
| **Europe** | **€9,031,677** | **35.54%** | €3,706,993 | 18,030 | 7,940 |
| **Pacific** | **€5,886,570** | **23.17%** | €2,394,936 | 13,345 | 6,718 |

### Country-Level Performance & 2013 Growth
| Rank | Country | Revenue (EUR) | Share | Units | Orders | Customers | AOV (EUR) | Margin | 2012→2013 YoY |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **1** | **United States** | €9,018,037 | 35.49% | 21,344 | 9,567 | 7,819 | €942.62 | 41.54% | **+280.08%** |
| **2** | **Australia** | €5,886,570 | 23.17% | 13,345 | 6,718 | 3,591 | €876.24 | 40.68% | +103.89% |
| **3** | **United Kingdom** | €3,876,316 | 15.26% | 6,906 | 3,031 | 1,913 | **€1,278.89** | 40.99% | +198.01% |
| **4** | **Germany** | €2,789,194 | 10.98% | 5,625 | 2,484 | 1,780 | **€1,122.86** | 41.02% | +189.47% |
| **5** | **France** | €2,366,166 | 9.31% | 5,499 | 2,425 | 1,805 | €975.74 | 41.15% | +143.60% |
| **6** | **Canada** | €1,473,725 | 5.80% | 7,620 | 3,375 | 1,571 | **€436.66** | **41.91%** | +235.00% |

### Regional Diagnostic Takeaways
- **United States Sub-Region Imbalance:** Within the US (€9.02M), **Southwest** (€5.49M, 21.61% of global sales) and **Northwest** (€3.51M, 13.80%) drive **99.77%** of domestic revenue. **Southeast (€11.8K)**, **Northeast (€6.3K)**, and **Central (€2.9K)** combined represent just **0.08%** of global sales—indicating either a missing fulfillment/distribution footprint or untargeted marketing in the Eastern & Central US.
- **Europe's Premium Basket Profile:** The UK (€1,279 AOV) and Germany (€1,123 AOV) generate **20–39% higher basket sizes** than the global mean, making Europe the highest-efficiency market per order processed.
- **Australia Customer Loyalty:** Australia generates the second-highest revenue (€5.89M) from only 3,591 customers—averaging **1.87 orders and €1,639 revenue per customer**, the highest customer lifetime value (CLV) of any country.

---

## 5. Product, Color & Category Profitability

### Revenue vs. Volume by Product Color
| Color | Revenue (EUR) | Rev. Share | Units Sold | Unit Share | Gross Margin | Strategic Role |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Black** | **€7,636,676** | **30.05%** | 9,832 | 16.29% | 42.44% | Core revenue & margin anchor |
| **Red** | €6,464,977 | 25.44% | 4,904 | 8.13% | 39.22% | High-ticket Road-150 flagship driver |
| **Silver** | €4,502,759 | 17.72% | 3,421 | 5.67% | **45.51%** | Highest-margin bike finish |
| **Yellow** | €4,281,610 | 16.85% | 4,799 | 7.95% | 36.88% | Touring & mid-range volume |
| **Blue** | €2,035,952 | 8.01% | 3,970 | 6.58% | 39.03% | Secondary Touring/Helmet tier |
| **NA** *(Accessories)* | €385,828 | 1.52% | **28,919** | **47.93%** | **62.60%** | Traffic driver & margin booster |
| **Multi** *(Apparel)* | €97,542 | 0.38% | 3,926 | 6.51% | 23.00% | Low-margin promotional apparel (*AWC Logo Cap*) |
| **White** | €4,531 | 0.02% | 568 | 0.94% | **62.60%** | Niche accessories |

### Product Line Breakdown
- **Road (`R`):** **€12.45M (49.01%)** revenue | 15,502 units | 38.30% margin — largest revenue pillar.
- **Mountain (`M`):** **€8.97M (35.31%)** revenue | 16,889 units | **45.87% margin** — highest-margin bike category (+757 bps above Road).
- **Touring (`T`):** **€3.45M (13.57%)** revenue | 4,590 units | 38.07% margin.
- **Standard / Accessories (`S`):** **€535.7K (2.11%)** revenue | **23,358 units (38.7%)** | **49.98% margin**.

### Top Product Models & SKUs
- **Top 3 Models by Revenue** account for **60.6% of total company revenue**:
  1. **Mountain-200:** €7.03M (27.65% share, 3,552 units, **45.60% margin**)
  2. **Road-150:** €4.61M (18.13% share, 1,511 units, 39.32% margin)
  3. **Road-250:** €3.77M (14.83% share, 1,903 units, 37.90% margin)
- **Top Single SKU by Revenue:** *Mountain-200 Black, 46* (€1.22M, 620 units), followed closely by *Mountain-200 Black, 42* (€1.20M, 614 units) and *Mountain-200 Silver, 38* (€1.18M, 596 units).
- **Top Volume SKUs:** *Water Bottle - 30 oz.* (4,244 units, 7.03% of total units), *Patch Kit/8 Patches* (3,191 units), and *Mountain Tire Tube* (3,095 units).

---

## 6. Customer Demographics & Currency Exposure

### Customer Profile
- **Gender Split:** Virtually balanced — **Female** customers generate **€12.78M (50.29%)** across 9,130 buyers; **Male** customers generate **€12.63M (49.71%)** across 9,349 buyers.
- **Marital Status:** **Married** customers represent **52.48% of revenue (€13.34M)** vs. **Single** customers at **47.52% (€12.07M)**.

### Multi-Currency FX Exposure
| Currency | Local Revenue | EUR-Normalized Revenue | Share of Total | FX Exposure Note |
| :---: | :---: | :---: | :---: | :--- |
| **USD** | $14,693,465 | **€14,112,049** | **55.54%** | Primary FX risk (includes US + cross-border EUR/CA orders booked in USD) |
| **AUD** | A$9,051,988 | €5,877,914 | 23.13% | Second-largest currency exposure |
| **GBP** | £3,388,350 | €3,873,285 | 15.24% | High-AOV UK revenue |
| **CAD** | C$1,806,517 | €1,308,976 | 5.15% | Canada local currency |
| **DEM** | DM 237,785 | €237,785 | 0.94% | **Governance Flag:** 76 German orders; fallback rate `1.0` vs. fixed `1.95583` peg |

---

## 7. Strategic Recommendations & Next Steps

| Priority | Initiative | Target Impact | Concrete Action |
| :---: | :--- | :--- | :--- |
| **P1** | **US East & Central Market Expansion** | Unlock +€2–4M incremental annual revenue | Audit fulfillment lead times and launch targeted regional campaigns in US Southeast, Northeast, and Central territories. |
| **P2** | **Canada AOV Optimization & Bundling** | Lift Canada AOV from €437 toward €700+ | Introduce checkout bundles pairing high-margin accessories (*Water Bottle*, *Sport-100 Helmet*) with *Mountain-200* and *Road-250* bikes. |
| **P3** | **Shift Mix Toward Mountain-200 & Silver/Black Finishes** | Expand blended gross margin by +100–150 bps | Prioritize inventory allocation for *Mountain-200* (45.6% margin) and *Silver* finishes (45.5% margin) ahead of Q4 peak demand, especially in UK & Germany. |
| **P4** | **Catalog Rationalization** | Reduce holding & maintenance overhead | Only 158 of 606 SKUs (26.1%) recorded sales; archive or discontinue non-performing SKUs and re-price low-margin *Multi* apparel (23.0% margin). |
| **P5** | **BI & FX Data Governance Upgrade** | Audit-grade financial reporting | Implement historical daily FX conversion (`OrderDate × CurrencyCode`), apply the official `1.95583` fixed conversion for legacy `DEM` rows, and enforce unidirectional Star Schema relationships where bi-directional cross-filtering is not required. |

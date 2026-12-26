# DAX Measures, Data Model & ETL Technical Documentation

This document provides the complete technical specification of the **Global Sales Analysis** Power BI Semantic Model (`powerbi/Global Sales.SemanticModel/`), extracted directly from the TMDL definitions.

---

## 1. Star Schema Data Model Overview

### Core Tables
| Table Name | Role | Source / Engine | Key Transformations |
| :--- | :--- | :--- | :--- |
| `factInternetSales` | **Fact Table** | Excel (`Data.xlsx`) via Power Query | Unpivots 6 currency columns (`29`, `6`, `98`, `19`, `36`, `100`), removes 59 `NULL` rows (60,398 → 60,339), maps `Currency Code`, divides by ECB `Exchange Rate` to compute `Sales Amount EUR`. Includes DAX calculated column `Late Shipment`. |
| `dimCustomer` | **Dimension** | Excel (`Data.xlsx`) via Power Query | Expands `M`/`F` to `Male`/`Female`, combines `FirstName` + `LastName` into `Customer Name`, extracts `Username` before `@`, computes `Age` & `Age Buckets` (`30 Plus`, `40 Plus`, `50 Plus`, `Others`). |
| `dimProduct` | **Dimension** | Excel (`Data.xlsx`) via Power Query | 606 SKUs with multilingual descriptions (English, German, French, Arabic, etc.), `Color`, `ProductLine`, `Class`, `ModelName`, `StandardCost`, `ListPrice`. |
| `dimSalesTerritory` | **Dimension** | Excel (`Data.xlsx`) via Power Query | Filters out `NA` territory; retains 10 active regions across 6 countries (`Australia`, `Canada`, `France`, `Germany`, `United Kingdom`, `United States`) and 3 groups (`North America`, `Europe`, `Pacific`). |
| `Exchange Rates` | **Dimension / FX** | Live Web Scrape (ECB) via Power Query | Parses `TABLE.forextable` from `ecb.europa.eu` to retrieve live Euro reference spot rates (`Currency Code`, `Currency Name`, `Exchange Rate`). |
| `Calender Table` | **Date Dimension** | DAX (`CALENDARAUTO()`) | Marked as Date Table (`dataCategory: Time`). Columns: `Date`, `Year`, `Month`, `Month Name` (sorted by `Month`), `Month Year`. |
| `dimCurrency` | **Disconnected Slicer** | Excel + Merge with `Exchange Rates` | Filtered to 6 reporting currencies (`AUD`, `CAD`, `DEM`, `EUR`, `GBP`, `USD`); null ECB rates (`EUR`, `DEM`) replaced with `1`. Drives dynamic currency conversion via `TREATAS`. |
| `#Measures` | **Measure Table** | Empty M table | Houses all 27 explicit DAX measures (`discourageImplicitMeasures` enabled on model). |
| `Time Intelligence` | **Calculation Group** | Tabular Editor (`__TEdtr = 1`) | 4 reusable calculation items: `YTD`, `MTD`, `PY`, `YoY`. |
| `Data Type` | **Parameter Table** | Static M table | Contains `Number` and `Percentage` values to toggle display format via `[Switched]`. |
| `Data Profile` | **Metadata / QA** | Power Query `Table.Profile` | Captures column-level data profiling statistics (Count, NullCount, DistinctCount, Min, Max, Average, StdDev). |

### Relationships
| From Table (Many) | To Table (One) | Join Column | Cross-Filter Direction |
| :--- | :--- | :--- | :--- |
| `factInternetSales` | `Calender Table` | `OrderDate` → `Date` | Single |
| `factInternetSales` | `Exchange Rates` | `Currency Code` → `Currency Code` | Single |
| `factInternetSales` | `dimCustomer` | `CustomerKey` → `CustomerKey` | Both |
| `factInternetSales` | `dimProduct` | `ProductKey` → `ProductKey` | Both |
| `factInternetSales` | `dimSalesTerritory` | `SalesTerritoryKey` → `SalesTerritoryKey` | Both |

> **Architecture Note:** `dimCurrency` is intentionally **disconnected** so selecting a display currency in the slicer does not filter out transactions booked in other currencies; instead, `[Currency Conversion]` applies `TREATAS` to look up the chosen display exchange rate and convert all EUR-normalized sales dynamically.

---

## 2. Row-Level Security (RLS) Specification

Six static RLS roles are defined in `powerbi/Global Sales.SemanticModel/definition/roles/` with `modelPermission: read`:

| Role Name | Target Table | DAX Filter Expression |
| :--- | :--- | :--- |
| `Australia` | `dimSalesTerritory` | `[SalesTerritoryCountry] = "Australia"` |
| `Canada` | `dimSalesTerritory` | `[SalesTerritoryCountry] = "Canada"` |
| `France` | `dimSalesTerritory` | `[SalesTerritoryCountry] = "France"` |
| `Germany` | `dimSalesTerritory` | `[SalesTerritoryCountry] = "Germany"` |
| `United Kingdom` | `dimSalesTerritory` | `[SalesTerritoryCountry] = "United Kingdom"` |
| `US` | `dimSalesTerritory` | `[SalesTerritoryCountry] = "United States"` |

*Note: Power BI Publish to Web prohibits RLS-enabled models; therefore, the live public demo uses an RLS-free deployment while this repository preserves the full enterprise RLS configuration.*

---

## 3. Calculation Group (`Time Intelligence`)

```dax
// YTD
CALCULATE ( SELECTEDMEASURE (), DATESYTD ( 'Calender Table'[Date] ) )

// MTD
CALCULATE ( SELECTEDMEASURE (), DATESMTD ( 'Calender Table'[Date] ) )

// PY
CALCULATE ( SELECTEDMEASURE (), SAMEPERIODLASTYEAR ( 'Calender Table'[Date] ) )

// YoY
VAR TY = SELECTEDMEASURE ()
VAR PY = CALCULATE ( SELECTEDMEASURE (), SAMEPERIODLASTYEAR ( 'Calender Table'[Date] ) )
RETURN
    TY - PY
```

---

## 4. Complete DAX Measures Catalog (`#Measures`)

### Core Revenue & Volume
```dax
Total Sales Amount =
SUM ( factInternetSales[Sales Amount EUR] )

Number of Sales =
COUNTROWS ( factInternetSales )

Target Sales =
[Number of Sales] * 0.8
```

### Dynamic Multi-Currency Conversion & Switching
```dax
Currency Conversion =
VAR salesEUR =
    SUM ( factInternetSales[Sales Amount EUR] )
RETURN
    IF (
        ISFILTERED ( dimCurrency[CurrencyAlternateKey] ),
        salesEUR
            * CALCULATE (
                MAX ( dimCurrency[Exchange Rate] ),
                TREATAS (
                    VALUES ( dimCurrency[CurrencyAlternateKey] ),
                    factInternetSales[Currency Code]
                )
            ),
        salesEUR
    )

% Currency Conversion =
VAR salesAllCountries =
    CALCULATE ( [Currency Conversion], ALL ( dimSalesTerritory ) )
RETURN
    DIVIDE ( [Currency Conversion], salesAllCountries )

Switched =
SWITCH (
    SELECTEDVALUE ( 'Data Type'[Type] ),
    "Percentage", [% Currency Conversion],
    "Number", [Currency Conversion],
    [Currency Conversion]
)

Currency Table Filtered =
IF (
    ISFILTERED ( dimCurrency ),
    SELECTEDVALUE ( dimCurrency[CurrencyName] ),
    "No Currency Selected"
)
```

### Time Intelligence & YoY Growth
```dax
% Sales YoY Growth =
VAR salesAmountCurrentYear =
    [Total Sales Amount]
        - CALCULATE (
            [Total Sales Amount],
            PARALLELPERIOD ( 'Calender Table'[Date], -12, MONTH )
        )
VAR totalSalesExceptLatestYear =
    CALCULATE (
        [Total Sales Amount],
        PARALLELPERIOD ( 'Calender Table'[Date], -12, MONTH )
    )
RETURN
    DIVIDE ( salesAmountCurrentYear, totalSalesExceptLatestYear )

Sales Amount Current Year =
[Total Sales Amount]
    - CALCULATE (
        [Total Sales Amount],
        PARALLELPERIOD ( 'Calender Table'[Date], -12, MONTH )
    )

Total Sales Amount All Except Latest Year =
CALCULATE (
    [Total Sales Amount],
    PARALLELPERIOD ( 'Calender Table'[Date], -12, MONTH )
)

Sales Amount LY =
CALCULATE ( [Currency Conversion], DATEADD ( 'Calender Table'[Date], -1, YEAR ) )

Sales Amount LM =
CALCULATE ( [Currency Conversion], DATEADD ( 'Calender Table'[Date], -1, MONTH ) )

Acumulative Sales =
CALCULATE ( [Currency Conversion], DATESYTD ( 'Calender Table'[Date] ) )

Acumulative Sales LY =
CALCULATE ( [Sales Amount LY], DATESYTD ( 'Calender Table'[Date] ) )

Selected Year Minus One =
VAR selectedYearMinusOne =
    IF (
        ISFILTERED ( 'Calender Table'[Year] ),
        SELECTEDVALUE ( 'Calender Table'[Year] ) - 1,
        "No Year Was Selected"
    )
RETURN
    CALCULATE ( [Currency Conversion], 'Calender Table'[Year] = selectedYearMinusOne )

LY vs TY Difference =
VAR ty =
    CALCULATE (
        [Currency Conversion],
        'Calender Table'[Year] = SELECTEDVALUE ( 'Calender Table'[Year] )
    )
RETURN
    ty - [Selected Year Minus One]
```

### Operations, Logistics & Conditional Formatting
```dax
Late Orders =
CALCULATE (
    [Total Sales Amount],
    KEEPFILTERS ( factInternetSales[Late Shipment] = "Late Shipment" )
)

Number of Late Orders =
CALCULATE (
    [Number of Sales],
    KEEPFILTERS ( factInternetSales[Late Shipment] = "Late Shipment" )
)

Orders greater than 100 =
CALCULATE (
    [Number of Sales],
    FILTER ( factInternetSales, [Total Sales Amount] > 100 )
)

% Indicator YoY Sales Growth =
SWITCH (
    TRUE (),
    [% Sales YoY Growth] < 0.1, UNICHAR ( 9660 ),
    [% Sales YoY Growth] > 0.1, UNICHAR ( 9650 ),
    BLANK ()
) & FORMAT ( [% Sales YoY Growth], "Percent" )

Color =
SWITCH ( TRUE (), [% Sales YoY Growth] > 0, "Green", "Red" )

Title =
VAR ty = SELECTEDVALUE ( 'Calender Table'[Year] )
VAR ly = SELECTEDVALUE ( 'Calender Table'[Year] ) - 1
RETURN
    IF (
        ISFILTERED ( 'Calender Table'[Year] ),
        ty & " vs " & ly & " Difference",
        "Please select a year from the year slicer"
    )

Current Selection =
VAR SelectedCustomer =
    IF (
        ISFILTERED ( dimCustomer[Customer Name] ),
        CONCATENATEX (
            VALUES ( dimCustomer[Customer Name] ),
            dimCustomer[Customer Name],
            ", ",
            dimCustomer[Customer Name], ASC
        )
    )
VAR SelectedCountry = SELECTEDVALUE ( dimSalesTerritory[SalesTerritoryCountry] )
VAR SelectedProduct = SELECTEDVALUE ( dimProduct[EnglishProductName] )
RETURN
    SelectedCustomer & IF ( ISBLANK ( SelectedCustomer ), "", " / " )
        & SelectedCountry & IF ( ISBLANK ( SelectedCountry ), "", " / " )
        & SelectedProduct
```

### Analytical / Filter-Context Demonstration Measures
```dax
Iterator SUMX =
SUMX (
    FILTER (
        factInternetSales,
        RELATED ( dimCustomer[Age Buckets] ) IN VALUES ( dimCustomer[Age Buckets] )
    ),
    factInternetSales[Sales Amount EUR]
)

% Sales Amount Selected Age Bucket =
DIVIDE (
    [Iterator SUMX],
    CALCULATE ( [Total Sales Amount], ALL ( dimCustomer[Age Buckets] ) ),
    1
)

Total Sales Amount CALCULATE =
CALCULATE ( [Total Sales Amount], dimProduct[Color] = "Blue" )

Total Sales Amount FILTER =
CALCULATE ( [Total Sales Amount], FILTER ( dimProduct, dimProduct[Color] = "Blue" ) )

Total Sales Amount KEEPFILTERS =
CALCULATE ( [Total Sales Amount], KEEPFILTERS ( dimProduct[Color] = "Blue" ) )
```

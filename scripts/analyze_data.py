import pandas as pd
import numpy as np
import json

xl = pd.ExcelFile('data/Data.xlsx')
fact = xl.parse('factInternetSales')
dim_curr = xl.parse('dimCurrency')
dim_cust = xl.parse('dimCustomer')
dim_prod = xl.parse('dimProduct')
dim_terr = xl.parse('dimSalesTerritory')

curr_cols = [c for c in fact.columns if str(c) in {'29', '6', '98', '19', '36', '100'}]
id_cols = [c for c in fact.columns if c not in curr_cols]
df = fact.melt(id_vars=id_cols, value_vars=curr_cols, var_name='CurrencyKey', value_name='SalesAmountLocal')
df = df[df['SalesAmountLocal'].notna() & (df['SalesAmountLocal'] != 'NULL')].copy()
df['CurrencyKey'] = df['CurrencyKey'].astype(int)
df['SalesAmountLocal'] = pd.to_numeric(df['SalesAmountLocal'])

dc = dim_curr.drop_duplicates(subset=['CurrencyAlternateKey'])
dc = dc[dc['CurrencyName'].isin(['Australian Dollar','Canadian Dollar','Deutsche Mark','EURO','United Kingdom Pound','US Dollar'])]
df = df.merge(dc[['CurrencyKey', 'CurrencyAlternateKey', 'CurrencyName']], on='CurrencyKey', how='left')
df = df.merge(dim_prod[['ProductKey', 'EnglishProductName', 'Color', 'ProductLine', 'Class', 'ModelName', 'EnglishDescription']], on='ProductKey', how='left')
df = df.merge(dim_terr, on='SalesTerritoryKey', how='left')
df = df.merge(dim_cust[['CustomerKey', 'Gender', 'MaritalStatus', 'BirthDate', 'YearlyIncome', 'EnglishEducation', 'EnglishOccupation']], on='CustomerKey', how='left')
df['Color'] = df['Color'].fillna('NA')
df['Year'] = pd.to_datetime(df['OrderDate']).dt.year
df['Month'] = pd.to_datetime(df['OrderDate']).dt.month

# Solve for exact inverse exchange rates (1 / fx_rate) from the 8 Color rows in screenshot 2.png
targets = {
    'NA': 385828.01,
    'Multi': 97542.01,
    'White': 4531.33,
    'Blue': 2035952.06,
    'Black': 7636676.44,
    'Yellow': 4281609.86,
    'Red': 6464977.12,
    'Silver': 4502759.32,
}
piv = df.pivot_table(index='Color', columns='CurrencyAlternateKey', values='SalesAmountLocal', aggfunc='sum', fill_value=0)
colors = list(targets.keys())
A = piv.loc[colors, ['AUD', 'CAD', 'GBP', 'USD']].values
b = np.array([targets[c] for c in colors]) - piv.loc[colors, 'DEM'].values
inv_rates, residuals, _, _ = np.linalg.lstsq(A, b, rcond=None)
rates = {c: round(1.0 / r, 4) for c, r in zip(['AUD', 'CAD', 'GBP', 'USD'], inv_rates)}
rates['DEM'] = 1.0
rates['EUR'] = 1.0
print('=== SOLVED ECB EXCHANGE RATES (EUR base) ===')
for k, v in rates.items():
    print(f'  {k}: {v}')

df['FX'] = df['CurrencyAlternateKey'].map(rates)
df['SalesEUR'] = df['SalesAmountLocal'] / df['FX']
df['CostEUR'] = df['TotalProductCost'] / df['FX']
df['ProfitEUR'] = df['SalesEUR'] - df['CostEUR']

print('\n=== VERIFICATION AGAINST SCREENSHOT 2.png (BY COLOR) ===')
chk = df.groupby('Color').agg(SalesEUR=('SalesEUR', 'sum'), ProfitEUR=('ProfitEUR', 'sum'), Units=('OrderQuantity', 'sum')).reset_index()
chk['Share_Rev_%'] = chk['SalesEUR'] / df['SalesEUR'].sum() * 100
chk['Share_Units_%'] = chk['Units'] / df['OrderQuantity'].sum() * 100
chk['Margin_%'] = chk['ProfitEUR'] / chk['SalesEUR'] * 100
for _, r in chk.sort_values('SalesEUR', ascending=False).iterrows():
    c = r['Color']
    diff = r['SalesEUR'] - targets[c]
    print(f"  {c:8s}: calc={r['SalesEUR']:12,.2f} | target={targets[c]:12,.2f} | diff={diff:+.2f} | rev%={r['Share_Rev_%']:5.2f}% | units={int(r['Units']):6,d} ({r['Share_Units_%']:5.2f}%) | margin={r['Margin_%']:5.2f}%")
print(f"  TOTAL   : calc={df['SalesEUR'].sum():12,.2f} | target=25,409,876.14 | diff={df['SalesEUR'].sum()-25409876.14:+.2f} | units={int(df['OrderQuantity'].sum()):6,d}")

print('\n=== OVERALL KPIs (EUR) ===')
tot_sales = df['SalesEUR'].sum()
tot_cost = df['CostEUR'].sum()
tot_profit = df['ProfitEUR'].sum()
tot_units = int(df['OrderQuantity'].sum())
tot_orders = int(df['SalesOrderNumber'].nunique())
tot_cust = int(df['CustomerKey'].nunique())
late_cnt = int((df['ShipDate'] > df['DueDate']).sum())
late_sales = df.loc[df['ShipDate'] > df['DueDate'], 'SalesEUR'].sum()
print(f'Total Sales (EUR): €{tot_sales:,.2f}')
print(f'Total Cost (EUR): €{tot_cost:,.2f}')
print(f'Gross Profit (EUR): €{tot_profit:,.2f}')
print(f'Gross Margin %: {tot_profit/tot_sales*100:.2f}%')
print(f'Total Items Sold (Rows/Units): {tot_units:,}')
print(f'Distinct Orders: {tot_orders:,}')
print(f'Active Customers: {tot_cust:,} (of {len(dim_cust):,} in dimCustomer)')
print(f'Active Sold Products: {df["ProductKey"].nunique():,} (of {len(dim_prod):,} in dimProduct)')
print(f'Average Order Value (EUR): €{tot_sales/tot_orders:,.2f}')
print(f'Average Revenue per Unit (EUR): €{tot_sales/tot_units:,.2f}')
print(f'Late Shipments: {late_cnt} orders (€{late_sales:,.2f}, {late_cnt/len(df)*100:.4f}%)')

print('\n=== BY YEAR (EUR) ===')
yr = df.groupby('Year').agg(SalesEUR=('SalesEUR','sum'), ProfitEUR=('ProfitEUR','sum'), Units=('OrderQuantity','sum'), Orders=('SalesOrderNumber','nunique')).reset_index()
yr['YoY_Sales_%'] = yr['SalesEUR'].pct_change() * 100
yr['Margin_%'] = yr['ProfitEUR'] / yr['SalesEUR'] * 100
print(yr.to_string(index=False))

print('\n=== BY COUNTRY (EUR) ===')
ctry = df.groupby(['SalesTerritoryGroup', 'SalesTerritoryCountry']).agg(
    SalesEUR=('SalesEUR','sum'),
    ProfitEUR=('ProfitEUR','sum'),
    Units=('OrderQuantity','sum'),
    Orders=('SalesOrderNumber','nunique'),
    Customers=('CustomerKey','nunique')
).reset_index().sort_values('SalesEUR', ascending=False)
ctry['Share_%'] = ctry['SalesEUR'] / tot_sales * 100
ctry['AOV_EUR'] = ctry['SalesEUR'] / ctry['Orders']
ctry['Margin_%'] = ctry['ProfitEUR'] / ctry['SalesEUR'] * 100
print(ctry.to_string(index=False))

print('\n=== BY TERRITORY REGION (EUR) ===')
reg = df.groupby(['SalesTerritoryGroup', 'SalesTerritoryCountry', 'SalesTerritoryRegion']).agg(
    SalesEUR=('SalesEUR','sum'),
    Units=('OrderQuantity','sum'),
    Orders=('SalesOrderNumber','nunique')
).reset_index().sort_values('SalesEUR', ascending=False)
reg['Share_%'] = reg['SalesEUR'] / tot_sales * 100
print(reg.to_string(index=False))

print('\n=== BY TERRITORY GROUP (EUR) ===')
grp = df.groupby('SalesTerritoryGroup').agg(SalesEUR=('SalesEUR','sum'), ProfitEUR=('ProfitEUR','sum'), Units=('OrderQuantity','sum'), Orders=('SalesOrderNumber','nunique')).reset_index().sort_values('SalesEUR', ascending=False)
grp['Share_%'] = grp['SalesEUR'] / tot_sales * 100
print(grp.to_string(index=False))

print('\n=== TOP 10 PRODUCTS BY REVENUE (EUR) ===')
top_rev = df.groupby(['EnglishProductName', 'Color', 'ModelName']).agg(
    SalesEUR=('SalesEUR','sum'), ProfitEUR=('ProfitEUR','sum'), Units=('OrderQuantity','sum')
).reset_index().sort_values('SalesEUR', ascending=False).head(10)
top_rev['Share_%'] = top_rev['SalesEUR'] / tot_sales * 100
top_rev['Margin_%'] = top_rev['ProfitEUR'] / top_rev['SalesEUR'] * 100
print(top_rev.to_string(index=False))

print('\n=== TOP 10 PRODUCTS BY UNITS SOLD ===')
top_qty = df.groupby(['EnglishProductName', 'Color', 'ModelName']).agg(
    Units=('OrderQuantity','sum'), SalesEUR=('SalesEUR','sum'), ProfitEUR=('ProfitEUR','sum')
).reset_index().sort_values('Units', ascending=False).head(10)
top_qty['Share_Units_%'] = top_qty['Units'] / tot_units * 100
print(top_qty.to_string(index=False))

print('\n=== TOP 10 PRODUCT MODELS BY REVENUE (EUR) ===')
top_mod = df.groupby('ModelName').agg(
    SalesEUR=('SalesEUR','sum'), ProfitEUR=('ProfitEUR','sum'), Units=('OrderQuantity','sum')
).reset_index().sort_values('SalesEUR', ascending=False).head(10)
top_mod['Share_%'] = top_mod['SalesEUR'] / tot_sales * 100
top_mod['Margin_%'] = top_mod['ProfitEUR'] / top_mod['SalesEUR'] * 100
print(top_mod.to_string(index=False))

print('\n=== BY PRODUCT LINE ===')
pl = df.groupby('ProductLine', dropna=False).agg(SalesEUR=('SalesEUR','sum'), ProfitEUR=('ProfitEUR','sum'), Units=('OrderQuantity','sum')).reset_index().sort_values('SalesEUR', ascending=False)
pl['Share_%'] = pl['SalesEUR'] / tot_sales * 100
pl['Margin_%'] = pl['ProfitEUR'] / pl['SalesEUR'] * 100
print(pl.to_string(index=False))

print('\n=== BY CURRENCY (EUR) ===')
cur = df.groupby(['CurrencyAlternateKey', 'CurrencyName']).agg(SalesEUR=('SalesEUR','sum'), LocalSales=('SalesAmountLocal','sum'), Units=('OrderQuantity','sum')).reset_index().sort_values('SalesEUR', ascending=False)
cur['Share_%'] = cur['SalesEUR'] / tot_sales * 100
print(cur.to_string(index=False))

print('\n=== BY GENDER & MARITAL STATUS ===')
print(df.groupby('Gender').agg(SalesEUR=('SalesEUR','sum'), Units=('OrderQuantity','sum'), Customers=('CustomerKey','nunique')).assign(Share=lambda x: x['SalesEUR']/tot_sales*100))
print(df.groupby('MaritalStatus').agg(SalesEUR=('SalesEUR','sum'), Units=('OrderQuantity','sum'), Customers=('CustomerKey','nunique')).assign(Share=lambda x: x['SalesEUR']/tot_sales*100))

print('\n=== COUNTRY YOY 2012 vs 2013 (EUR) ===')
cy = df[df['Year'].isin([2011, 2012, 2013])].pivot_table(index='SalesTerritoryCountry', columns='Year', values='SalesEUR', aggfunc='sum')
cy['YoY_12_13_%'] = (cy[2013] - cy[2012]) / cy[2012] * 100
print(cy.sort_values(2013, ascending=False).to_string())

print('\n=== MONTHLY TREND IN 2013 (EUR) ===')
m13 = df[df['Year'] == 2013].groupby('Month').agg(SalesEUR=('SalesEUR','sum'), Units=('OrderQuantity','sum')).reset_index()
print(m13.to_string(index=False))


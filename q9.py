import pandas as pd

# Data based on Sales_data [cite: 105]
sales_data = {
    'Region': ['East', 'Central', 'Central', 'Central', 'West'],
    'Manager': ['Martha', 'Hermann', 'Hermann', 'Timothy', 'Timothy'],
    'SalesMan': ['Alexander', 'Shelli', 'Luis', 'David', 'Stephen'],
    'Sale_amt': [113810.0, 25000.0, 43128.0, 6075.0, 67088.0]
}
df = pd.DataFrame(sales_data)

pivot_total = df.pivot_table(index=['Region', 'Manager', 'SalesMan'], values='Sale_amt', aggfunc='sum')
print(pivot_total)

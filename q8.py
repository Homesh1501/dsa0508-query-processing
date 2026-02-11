import pandas as pd

# Data based on Sales_data [cite: 105]
sales_data = {
    'Item': ['Television', 'Home Theater', 'Television', 'Cell Phone', 'Television'],
    'Units': [95, 50, 36, 27, 56]
}
df = pd.DataFrame(sales_data)

pivot_units = df.pivot_table(index='Item', values='Units', aggfunc='sum')
print(pivot_units)

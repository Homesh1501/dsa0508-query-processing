import pandas as pd

# Data based on Sales_data [cite: 105]
sales_data = {
    'Item': ['Television', 'Home Theater', 'Television', 'Cell Phone', 'Television'],
    'Sale_amt': [113810.0, 25000.0, 43128.0, 6075.0, 67088.0]
}
df = pd.DataFrame(sales_data)

pivot_table = df.pivot_table(index='Item', values='Sale_amt', aggfunc=['max', 'min'])
print(pivot_table)

import pandas as pd
import matplotlib.pyplot as plt

# Data based on alphabet_stock_data [cite: 99]
stock_data = {
    'Date': ['01-04-2020', '02-04-2020', '03-04-2020', '06-04-2020', '07-04-2020'],
    'Close': [1105.62, 1120.84, 1097.88, 1186.92, 1186.51]
}
df = pd.DataFrame(stock_data)
df['Date'] = pd.to_datetime(df['Date'], dayfirst=True)
df.set_index('Date', inplace=True)

df['Close'].plot(kind='line', title='Alphabet Inc. Stock Prices')
plt.ylabel('Price')
plt.show()

import pandas as pd
import matplotlib.pyplot as plt

# Data based on alphabet_stock_data [cite: 99]
stock_data = {
    'Date': ['01-04-2020', '02-04-2020', '03-04-2020', '06-04-2020', '07-04-2020'],
    'Volume': [2343100, 1964900, 2313400, 2664700, 2387300]
}
df = pd.DataFrame(stock_data)
df['Date'] = pd.to_datetime(df['Date'], dayfirst=True)

df.plot(x='Date', y='Volume', kind='bar', title='Alphabet Inc. Trading Volume')
plt.show()

import pandas as pd
import matplotlib.pyplot as plt

# Data provided in 
data = {
    'Date': ['10-03-16', '10-04-16', '10-05-16', '10-06-16', '10-07-16'],
    'Open': [774.25, 776.03, 779.31, 779.00, 779.66],
    'High': [776.07, 778.71, 782.07, 780.48, 779.66],
    'Low': [769.50, 772.89, 775.65, 775.54, 770.75],
    'Close': [772.56, 776.43, 776.47, 776.86, 775.08]
}
df = pd.DataFrame(data)
df['Date'] = pd.to_datetime(df['Date'])
df.set_index('Date', inplace=True)

df.plot()
plt.title('Financial data of Alphabet Inc.')
plt.show()

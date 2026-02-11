import pandas as pd
import numpy as np

# Data based on table in 
data = {
    'ord_no': [np.nan, np.nan, 70002.0, np.nan],
    'purch_amt': [np.nan, 270.65, 65.26, np.nan],
    'ord_date': [np.nan, '2012-09-10', np.nan, np.nan]
}
df = pd.DataFrame(data)

# Keep rows with at least 2 NaN values 
df_filtered = df[df.isnull().sum(axis=1) >= 2]
print(df_filtered)

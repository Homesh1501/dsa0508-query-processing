import pandas as pd
import numpy as np

# Data based on table in 
data = {
    'ord_no': [70001.0, np.nan, 70002.0, 70004.0],
    'purch_amt': [150.50, 270.65, 65.26, 110.50]
}
df = pd.DataFrame(data)

# Detect missing values 
print(df.isna())

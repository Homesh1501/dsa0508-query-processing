import pandas as pd
import numpy as np

# 1. Create the DataFrame based on the provided table 
data = {
    'ord_no': [70001, np.nan, 70002, 70004, np.nan, 70005, '--'],
    'purch_amt': [150.5, 270.65, 65.26, 110.5, 948.5, 2400.6, 5760],
    'ord_date': ['?', '2012-09-10', np.nan, '2012-08-17', '2012-09-10', '2012-07-27', '2012-09-10']
}
df = pd.DataFrame(data)

# 2. Set the option to opt-in to future behavior (removes the warning)
pd.set_option('future.no_silent_downcasting', True)

# 3. Find and replace missing values that do not have valuable information 
df_cleaned = df.replace(['?', '--'], np.nan).infer_objects(copy=False)

print("Original DataFrame with placeholders:")
print(df)
print("\nCleaned DataFrame (placeholders replaced with NaN):")
print(df_cleaned)

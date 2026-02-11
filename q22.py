import pandas as pd

df = pd.DataFrame({'name': ['Alberto Franco', 'Gino Mcneill', 'Ryan Parkes']})

# Swap cases in the 'name' column
df['name'] = df['name'].str.swapcase()
print(df)

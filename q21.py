import pandas as pd

df = pd.DataFrame({'Name': ['Alberto', 'Gino', 'Ryan', 'Eesha'],
                   'School': ['s001', 's002', 's001', 's001']})

# Find index where 'Alberto' exists in 'Name'
target = 'Alberto'
indices = df[df['Name'].str.contains(target)].index.tolist()
print(f"Index of '{target}': {indices}")

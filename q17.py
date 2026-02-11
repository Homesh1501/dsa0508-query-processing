import pandas as pd

# Data based on table in 
data = {
    'school': ['s001', 's002', 's003', 's001', 's002', 's004'],
    'age': [12, 12, 13, 13, 14, 12]
}
df = pd.DataFrame(data)

# Aggregate stats for age 
age_stats = df.groupby('school')['age'].agg(['mean', 'min', 'max'])
print(age_stats)

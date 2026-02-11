import pandas as pd

# 1. Create the dataframe based on the source table 
data = {
    'school_code': ['s001', 's002', 's003', 's001', 's002', 's004'],
    'class': ['V', 'V', 'VI', 'VI', 'V', 'VI'],
    'name': ['Alberto Franco', 'Gino Mcneill', 'Ryan Parkes', 'Eesha Hinton', 'Gino Mcneill', 'David Parkes'],
    'age': [12, 12, 13, 13, 14, 12],
    'height': [173, 192, 186, 167, 151, 159],
    'weight': [35, 32, 33, 30, 31, 32],
    'address': ['street1', 'street2', 'street3', 'street1', 'street2', 'street4']
}
df = pd.DataFrame(data, index=['S1', 'S2', 'S3', 'S4', 'S5', 'S6'])

# 2. Split the dataframe into groups based on school code [cite: 115]
grouped = df.groupby('school_code')

# 3. Check the type of GroupBy object as requested 
print(f"Type of GroupBy object: {type(grouped)}")

# 4. Display the groups to verify the split
print("\nGroups identified:")
for name, group in grouped:
    print(f"\nSchool Code: {name}")
    print(group)

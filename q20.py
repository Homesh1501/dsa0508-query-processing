import pandas as pd

data = {
    'WHO region': ['Western Pacific', 'Americas', 'Africa', 'Americas', 'Americas']
}
df = pd.DataFrame(data)

# Find index of a substring (e.g., 'Pacific') 
substring = 'Pacific'
result_indices = df[df['WHO region'].str.contains(substring)].index.tolist()

print(f"Indices containing '{substring}': {result_indices}")

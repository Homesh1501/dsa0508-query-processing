import pandas as pd
import numpy as np

# Create dataframe [cite: 106]
df = pd.DataFrame(np.random.randn(10, 4), columns=list('ABCD'))

def color_neg_red(val):
    color = 'red' if val < 0 else 'black'
    return f'color: {color}'

# Apply styling 
styled_df = df.style.map(color_neg_red)

# Print the data to see the values
print(styled_df.data)

import pandas as pd
import numpy as np

# 1. Create a dataframe of ten rows, four columns with random values [cite: 110]
df = pd.DataFrame(np.random.randn(10, 4), columns=list('ABCD'))

# 2. Set dataframe background Color black and font color yellow 
# We use a dictionary with CSS properties
styled_df = df.style.set_properties(**{
    'background-color': 'black',
    'color': 'yellow',
    'border-color': 'white'
})

# 3. Save to HTML so you can see the colors in your browser
output_file = "q12_styled_colors.html"
with open(output_file, "w") as f:
    f.write(styled_df.to_html())

print(f"Success! Open '{output_file}' in your web browser to see the black and yellow theme.")
print("\nData values (Console view):")
print(df)

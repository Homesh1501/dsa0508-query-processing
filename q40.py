import pandas as pd
import numpy as np

# 1. Define the sample dictionary data and list labels 
exam_data = {
    'name': ['Anastasia', 'Dima', 'Katherine', 'James', 'Emily', 'Michael', 'Matthew', 'Laura', 'Kevin', 'Jonas'],
    'score': [12.5, 9, 16.5, np.nan, 9, 20, 14.5, np.nan, 8, 19],
    'attempts': [1, 3, 2, 3, 2, 3, 1, 1, 2, 1],
    'qualify': ['yes', 'no', 'yes', 'no', 'no', 'yes', 'yes', 'no', 'no', 'yes']
}
labels = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j']

# 2. Create the DataFrame 
df = pd.DataFrame(exam_data, index=labels)

# 3. Select the 'name' and 'score' columns 
print("Select specific columns:")
# Using a list within brackets to select multiple columns
selected_columns = df[['name', 'score']]
print(selected_columns)

import pandas as pd

# Data based on jobs table [cite: 58-94]
jobs_data = {
    'JOB_ID': ['AD_PRES', 'AD_VP', 'AD_ASST', 'FI_MGR', 'FI_ACCOUNT'],
    'JOB_TITLE': ['President', 'Administration Vice President', 
                  'Administration Assistant', 'Finance Manager', 'Accountant']
}
df = pd.DataFrame(jobs_data)

sorted_df = df.sort_values(by='JOB_TITLE', ascending=False)
print(sorted_df)

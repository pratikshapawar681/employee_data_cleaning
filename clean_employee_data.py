import pandas as pd
import numpy as np

# Step 1: Read CSV properly
# If the CSV has one big column, we force pandas to split by comma
df = pd.read_csv("employee_data.csv", delimiter=',', engine='python')

# Step 2: Check columns
print("Columns in CSV:", df.columns.tolist())
print("\nFirst 5 rows before cleaning:\n", df.head())

# Step 3: Drop rows where 'emp_id' or 'name' is missing
if 'emp_id' in df.columns and 'name' in df.columns:
    df = df.dropna(subset=['emp_id', 'name'])
else:
    # If columns are stuck together, split manually
    df = df.iloc[:, 0].str.split(',', expand=True)
    df.columns = ['emp_id', 'name', 'email', 'joining_date', 'department', 'salary']
    df = df.dropna(subset=['emp_id', 'name'])

# Step 4: Clean emails (replace invalid ones with NaN)
df['email'] = df['email'].apply(lambda x: x if pd.notna(x) and '@' in str(x) else np.nan)

# Step 5: Fill missing joining_date with placeholder
df['joining_date'] = df['joining_date'].fillna('1900-01-01')

# Step 6: Standardize department names (capitalize)
df['department'] = df['department'].str.upper().fillna('UNKNOWN')

# Step 7: Reset index
df = df.reset_index(drop=True)

# Step 8: Show cleaned data
print("\nFirst 5 rows after cleaning:\n", df.head())

# Step 9: Save cleaned CSV
df.to_csv("employee_data_cleaned.csv", index=False)
print("\nCleaned data saved to 'employee_data_cleaned.csv'")

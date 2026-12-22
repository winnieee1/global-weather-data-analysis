
import pandas as pd

# Read the Data Dictionary
df = pd.read_csv(
    "Inspection_Results/data_dictionary.csv",
    keep_default_na=False
)

# Display basic information
print("========== DATA DICTIONARY VALIDATION ==========")

print("Total Fields:", len(df))

print("\nColumn Names:")
print(df.columns.tolist())

print("\nField Names:")
print(df["Field Name"].tolist())

# Check missing values
print("\nMissing Values:")

# Treat empty cells as missing, but preserve N/A
df_check = df.replace(r'^\s*$', pd.NA, regex=True)

print(df_check.isnull().sum())

# Check duplicate field names
print("\nDuplicate Field Names:")
print(df["Field Name"].duplicated().sum())

# Check expected number of columns
print("\nNumber of Columns:", len(df.columns))

# Identify fields with missing units
print("\nFields with Missing Units:")
print(df_check[df_check["Unit"].isnull()])

print("\n========== VALIDATION COMPLETED ==========")

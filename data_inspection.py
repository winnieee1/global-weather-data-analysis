
import pandas as pd
from pathlib import Path

# ==========================================
# 1. Sample Dataset Inspection
# ==========================================

sample_file = "Original_Dataset/2024/01001099999.csv"

df = pd.read_csv(sample_file)

print("Sample Dataset:")
print(df.head(5))

print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns)

print("\nDataset Information:")
df.info()


# ==========================================
# 2. Locate All CSV Files
# ==========================================

folder = Path("Original_Dataset/2024")

csv_files = list(folder.glob("*.csv"))

print("\nTotal CSV Files:", len(csv_files))


# ==========================================
# 3. Initialize Counters
# ==========================================

total_rows = 0
all_dates = []

missing_counts = {
    "TEMP": 0,
    "MAX": 0,
    "MIN": 0,
    "PRCP": 0
}

actual_missing = {
    "TEMP": 0,
    "MAX": 0,
    "MIN": 0,
    "PRCP": 0
}

invalid_temp_count = 0
invalid_prcp_count = 0
duplicate_count = 0
invalid_date_count = 0


# ==========================================
# 4. Inspect All CSV Files
# ==========================================

print("\nInspecting All CSV Files...")

for file in csv_files:

    df_temp = pd.read_csv(file)

    # Count Total Records
    total_rows += len(df_temp)

    #Count Date Range Inspection
    dates = pd.to_datetime(df_temp["DATE"], errors="coerce")

    invalid_dates = (
        dates.isnull() |
        (dates.dt.year != 2024)
    )

    invalid_date_count += invalid_dates.sum()

    #Count Duplicate Record Inspection
    duplicates = df_temp.duplicated(
    subset=["STATION", "DATE"]
    )

    duplicate_count += duplicates.sum()

    # Count NOAA Missing Value Markers
    missing_counts["TEMP"] += (
        df_temp["TEMP"] == 9999.9
    ).sum()

    missing_counts["MAX"] += (
        df_temp["MAX"] == 9999.9
    ).sum()

    missing_counts["MIN"] += (
        df_temp["MIN"] == 9999.9
    ).sum()

    missing_counts["PRCP"] += (
        df_temp["PRCP"] == 99.99
    ).sum()

    # Count Actual Missing Values
    for column in actual_missing:
        actual_missing[column] += (
            df_temp[column].isnull().sum()
        )

    # Check Invalid Temperature Records
    valid_temp = df_temp[
        (df_temp["MAX"] != 9999.9) &
        (df_temp["MIN"] != 9999.9)
    ]

    invalid_temp_count += (
        valid_temp["MAX"] < valid_temp["MIN"]
    ).sum()

    # Check Invalid Precipitation Records
    valid_prcp = df_temp[
        df_temp["PRCP"] != 99.99
    ]

    invalid_prcp_count += (
        valid_prcp["PRCP"] < 0
    ).sum()

    # Store valid dates for Date Range Inspection
    all_dates.extend(dates.dropna().tolist())

# ==========================================
# 5. Display Inspection Results
# ==========================================

print("\n========== DATA INSPECTION SUMMARY ==========")

print("\nTotal CSV Files:")
print(len(csv_files))

print("\nTotal Records:")
print(total_rows)

print("\nNOAA Missing Value Markers:")
print(missing_counts)

print("\nActual Missing Values (NaN):")
print(actual_missing)

print("\nInvalid Temperature Records:")
print("MAX < MIN:", invalid_temp_count)

print("\nInvalid Precipitation Records:")
print("PRCP < 0:", invalid_prcp_count)

print("\nDuplicate Records:")
print("Duplicate STATION + DATE:", duplicate_count)

print("\nDate Range Inspection:")

if all_dates:
    print("Start Date:", min(all_dates))
    print("End Date:", max(all_dates))

print("Invalid Dates:", invalid_date_count)

print("\n========== INSPECTION COMPLETED ==========")

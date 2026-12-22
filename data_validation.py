
import pandas as pd
from pathlib import Path

# Original Dataset Folder
original_folder = Path("Original_Dataset/2024")

# Get Original CSV Files
original_files = list(original_folder.glob("*.csv"))

print("Total Original CSV Files:", len(original_files))

# Organized Dataset Folder
folder = Path("Organized_Dataset/2024")

# Count CSV Files
csv_files = list(folder.glob("*.csv"))

print("Total Organized CSV Files:", len(csv_files))

# Compare File Counts
print("\nFile Count Validation:")

if len(original_files) == len(csv_files):
    print("PASS: Original and Organized file counts match.")
else:
    print("FAIL: File counts do not match.")

# Read One Organized CSV
sample_file = folder / "01001099999.csv"

df = pd.read_csv(sample_file)

# Check Dataset Structure
print("\nDataset Shape:")
print(df.shape)

# Check Missing Values
print("\nMissing Values:")
print(df[["TEMP", "MAX", "MIN", "PRCP"]].isnull().sum())

# Check PRCP Values
print("\nPRCP Sample:")
print(df["PRCP"].head(5))

# Check Remaining Missing Markers
print("\nRemaining NOAA Missing Markers:")

print("TEMP:", (df["TEMP"] == 9999.9).sum())
print("MAX:", (df["MAX"] == 9999.9).sum())
print("MIN:", (df["MIN"] == 9999.9).sum())
print("PRCP:", (df["PRCP"] == 99.99).sum())


# ==========================================
# Batch Validation - All Organized CSV Files
# ==========================================

print("\n========== BATCH VALIDATION ==========")

# Get Original and Organized File Names
original_names = {file.name for file in original_files}
organized_names = {file.name for file in csv_files}

# Compare File Names
missing_files = original_names - organized_names
extra_files = organized_names - original_names

print("\nFile Name Comparison:")
print("Missing Organized Files:", len(missing_files))
print("Extra Organized Files:", len(extra_files))

# Get Expected Columns from Original Dataset
expected_columns = pd.read_csv(
    original_folder / "01001099999.csv",
    nrows=0
).columns.tolist()

# Initialize Counters
readable_files = 0
unreadable_files = 0
incorrect_columns = 0

remaining_markers = {
    "TEMP": 0,
    "MAX": 0,
    "MIN": 0,
    "PRCP": 0
}

actual_missing_values = {
    "TEMP": 0,
    "MAX": 0,
    "MIN": 0,
    "PRCP": 0
}

# Inspect Every Organized CSV
print("\nChecking All Organized CSV Files...")

row_count_mismatches = 0

for file in csv_files:

    try:
        df_batch = pd.read_csv(file)

        readable_files += 1

        original_file = original_folder / file.name

        if original_file.exists():
            original_df = pd.read_csv(original_file)

            if len(original_df) != len(df_batch):
                row_count_mismatches += 1
                print("Row count mismatch:", file.name)
        else:
            print("Original file not found:", file.name)

        # Check Column Structure
        if df_batch.columns.tolist() != expected_columns:
            incorrect_columns += 1

        # Check Remaining NOAA Missing Markers
        remaining_markers["TEMP"] += (
            df_batch["TEMP"] == 9999.9
        ).sum()

        remaining_markers["MAX"] += (
            df_batch["MAX"] == 9999.9
        ).sum()

        remaining_markers["MIN"] += (
            df_batch["MIN"] == 9999.9
        ).sum()

        remaining_markers["PRCP"] += (
            df_batch["PRCP"] == 99.99
        ).sum()

        # Count Actual Missing Values (NaN)
        actual_missing_values["TEMP"] += df_batch["TEMP"].isna().sum()

        actual_missing_values["MAX"] += df_batch["MAX"].isna().sum()

        actual_missing_values["MIN"] += df_batch["MIN"].isna().sum()

        actual_missing_values["PRCP"] += df_batch["PRCP"].isna().sum()

    except Exception as e:
        unreadable_files += 1
        print("Error:", file.name, e)


# Display Batch Validation Results
print("\n========== BATCH VALIDATION RESULTS ==========")

print("Total Files Checked:", readable_files)
print("Unreadable Files:", unreadable_files)
print("Incorrect Column Structure:", incorrect_columns)

print("Missing Organized Files:", len(missing_files))
print("Extra Organized Files:", len(extra_files))

print("\nRemaining NOAA Missing Markers:")
print(remaining_markers)

print("\nActual Missing Values (NaN):")
print(actual_missing_values)

print("Row Count Mismatches:", row_count_mismatches)

print("\n========== BATCH VALIDATION COMPLETED ==========")

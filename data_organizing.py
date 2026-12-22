
import pandas as pd
from pathlib import Path

# ==========================================
# 1. Set Folder Paths
# ==========================================

input_folder = Path("Original_Dataset/2024")
output_folder = Path("Organized_Dataset/2024")

output_folder.mkdir(parents=True, exist_ok=True)

print("Input Folder:", input_folder)
print("Output Folder:", output_folder)


# ==========================================
# 2. Find All CSV Files
# ==========================================

csv_files = sorted(input_folder.glob("*.csv"))

print("\nTotal CSV Files:", len(csv_files))


# ==========================================
# 3. Batch Process All CSV Files
# ==========================================

processed_count = 0

print("\nStarting Batch Processing...")

for file in csv_files:

    # Read Original CSV
    df = pd.read_csv(file)

    # Replace NOAA Missing Value Markers
    df = df.replace({
        "TEMP": 9999.9,
        "MAX": 9999.9,
        "MIN": 9999.9,
        "PRCP": 99.99
    }, pd.NA)

    # Convert Target Columns to Numeric
    for column in ["TEMP", "MAX", "MIN", "PRCP"]:
        df[column] = pd.to_numeric(df[column])

    # Save Organized CSV
    output_file = output_folder / file.name

    df.to_csv(output_file, index=False)

    processed_count += 1

    # Display Progress
    if processed_count % 500 == 0:
        print("Processed:", processed_count, "files")


# ==========================================
# 4. Display Final Results
# ==========================================

print("\n========== ORGANIZING SUMMARY ==========")

print("Total Original CSV Files:", len(csv_files))
print("Successfully Processed:", processed_count)

print("\nOrganized Dataset Saved To:")
print(output_folder)

print("\n========== PROCESSING COMPLETED ==========")

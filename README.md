# Global Weather Data Analytics – Data Preparation

## Project Overview

This project focuses on the data preparation stage of the Global Weather Data Analytics project using Python and Pandas. It involves inspecting, organizing, cleaning, and validating the NOAA Global Summary of the Day (GSOD) 2024 dataset to prepare structured weather data for further analysis.

## Dataset Information

- **Dataset:** NOAA Global Summary of the Day (GSOD) 2024
- **Year:** 2024
- **Original CSV Files:** 12,159
- **Total Records:** Approximately 3.93 million
- **Attributes:** 28
- **Data Format:** CSV

*Note: The original and organized datasets are not included in this repository due to their large storage requirements.*

## Technologies Used

- Python
- Pandas
- CSV Data Processing

## Project Structure

```text
Data_Preparation/
│
├── Inspection_Results/
│   ├── data_dictionary.csv
│   ├── data_inspection_summary.csv
│   ├── data_validation_summary.csv
│   └── missing_invalid_values_summary.csv
│
├── data_dictionary_validation.py
├── data_inspection.py
├── data_organizing.py
├── data_validation.py
├── requirements.txt
└── README.md
```

## Key Activities

### 1. Data Inspection
- Inspected the original NOAA GSOD dataset.
- Examined dataset structure, attributes, and data formats.
- Generated data inspection summaries.

### 2. Data Organization
- Organized 12,159 CSV files into a structured dataset.
- Prepared the data for subsequent processing and analysis.

### 3. Data Validation
- Checked data consistency and validity.
- Identified missing and invalid values.
- Validated data against the data dictionary.

### 4. Data Dictionary Validation
- Checked dataset attributes against the defined data dictionary.
- Supported consistency across the processed dataset.

## Repository Contents

This repository contains the Python scripts and inspection reports used during the data preparation process.

The full datasets are excluded to keep the repository lightweight.

## Installation

Clone the repository:

```bash
git clone https://github.com/winnieee1/global-weather-data-analysis.git
cd global-weather-data-analysis
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Future Work

The prepared dataset will be used for further weather data analysis and visualization.

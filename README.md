# Boston Greenhouse Gas Data Cleaning and Validation

## Overview
This project focuses on cleaning, validating, and preparing a municipal greenhouse gas emissions dataset from the City of Boston for analysis using Python and pandas.

## Dataset
Source: Boston.gov Open Data  
The dataset includes greenhouse gas emissions by department, sector, fuel type, and fiscal year.

## Objectives
- Clean and standardize the dataset for analysis  
- Validate data quality (missing values, duplicates, data types)  
- Create structured outputs for downstream analysis  

## Data Issues Identified
- Non-numeric values ("-") in emissions column  
- Inconsistent and non-standard column names  
- Inconsistent formatting in categorical fields  

## Data Cleaning Steps
- Renamed columns for consistency and readability  
- Converted emissions data to numeric and handled invalid values  
- Removed rows with missing emissions data  
- Standardized categorical text fields  
- Removed duplicate records  
- Converted fiscal year to integer format  

## Outputs
- `data/cleaned_data.csv`: cleaned and standardized dataset  
- `data/sector_summary.csv`: aggregated emissions by sector and fiscal year  

## Validation and Analysis
A notebook is included to:
- Verify data quality after cleaning  
- Confirm absence of duplicates and missing values  
- Explore emissions trends by year and sector  

## Key Insight
Buildings represent the largest share of greenhouse gas emissions across the dataset. Emission levels remained relatively stable from 2005–2016, followed by a structural shift in 2017–2019 likely due to methodological or scope changes in reporting.

## Tools Used
- Python  
- pandas  
- Jupyter Notebook  

## Project Structure
```
video-game-data-cleaning/
│
├── data/
│ ├── raw_data.csv
│ ├── cleaned_data.csv
│ └── sector_summary.csv
│
├── src/
│ └── clean_data.py
│
├── notebook/
│ └── summary.ipynb
│
├── README.md
└── requirements.txt
```


## Summary
This project simulates real-world data preparation for municipal climate reporting and analysis by transforming raw public data into a clean, usable format.
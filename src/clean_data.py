import pandas as pd
df = pd.read_csv('data/raw_data.csv')

# Drop duplicates to ensure data integrity
df = df.drop_duplicates()

# Rename the columns to be consistent and easier to work with
df.columns = [
    "protocol",
    "department_longname",
    "department",
    "sector",
    "fuel_type",
    "year",
    "emissions_tco2e"
]

# Fix emissions column to ensure it's numeric and handle any non-numeric values
df['emissions_tco2e'] = pd.to_numeric(df['emissions_tco2e'], errors='coerce')

# Drop rows with missing values in GHG columns
df = df.dropna(subset=['emissions_tco2e'])

# Accurately rename the year column to reflect that it's fiscal year
df.rename(columns={'year': 'fiscal_year'}, inplace=True)

# Ensure the fiscal_year column is numeric
df['fiscal_year'] = pd.to_numeric(df['fiscal_year'], errors='coerce')

# Convert fiscal_year to integer type after ensuring all values are numeric
df['fiscal_year'] = df['fiscal_year'].astype(int)

# Handle missing values in fiscal_year by dropping those rows, as fiscal year is essential for analysis
df = df.dropna(subset=['fiscal_year'])

# Standardize text fields
text_cols = ['department', 'sector', 'fuel_type']

for col in text_cols:
    df[col] = df[col].str.strip().str.title()

# Create an emissions by sector per year
sector_summary = df.groupby(['fiscal_year', 'sector'])['emissions_tco2e'].sum().reset_index()

# Save the cleaned data to a new CSV file
df.to_csv('data/cleaned_data.csv', index=False)

# Save the sector summary to a new CSV file
sector_summary.to_csv('data/sector_summary.csv', index=False)
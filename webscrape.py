import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Suppress warnings  
import warnings
warnings.filterwarnings('ignore')

# Archived Wikipedia page URL
URL = "https://web.archive.org/web/20230902185326/https://en.wikipedia.org/wiki/List_of_countries_by_GDP_%28nominal%29"

# Read all tables from the page
tables = pd.read_html(URL)

# Optional: Check how many tables were extracted
print(f"Total tables extracted: {len(tables)}")

# Loop through and display a sample of each to find the right one
for i, table in enumerate(tables):
    print(f"\n🧾 Table {i}")
    print(table.head())

# ✅ Let's assume the correct GDP table is tables[3] (based on the output above)
gdp_table = tables[3]

# Print columns to see the actual structure
print(f"\nActual columns: {list(gdp_table.columns)}")
print(f"Number of columns: {len(gdp_table.columns)}")

# Use the actual column names (from the output, we can see it has 8 columns)
# We'll focus on country and GDP columns
print("\nFirst few rows:")
print(gdp_table.head())

# Clean the data using the actual column structure
# The columns are multi-level, so we'll access them properly
country_col = ('Country/Territory', 'Country/Territory')
gdp_col = ('United Nations[15]', 'Estimate')  # Using UN estimates

# Drop rows with missing data (optional)
gdp_table = gdp_table.dropna()

# Convert GDP column to numeric (remove commas and convert to int)
gdp_table[gdp_col] = gdp_table[gdp_col].replace({',': ''}, regex=True)
gdp_table[gdp_col] = pd.to_numeric(gdp_table[gdp_col], errors='coerce')

# Remove rows where GDP is NaN after conversion
gdp_table = gdp_table.dropna(subset=[gdp_col])

# Sort by GDP descending and get top 10
top10 = gdp_table.sort_values(by=gdp_col, ascending=False).head(10)

# ✅ Display the top 10 countries by GDP
print("\n🌍 Top 10 Countries by GDP (Nominal):")
print(top10[[country_col, gdp_col]])

# Plot bar chart
plt.figure(figsize=(12, 6))
countries = top10[country_col].tolist()
gdp_values = top10[gdp_col].tolist()

plt.bar(countries, [gdp/1000000 for gdp in gdp_values], color='teal')
plt.title('Top 10 Countries by GDP (Nominal)')
plt.xlabel('Country')
plt.ylabel('GDP (in Trillions USD)')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
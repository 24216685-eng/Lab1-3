# How does natural gas production level and country affect GDP in North America?

import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

# Display settings
pd.set_option('display.max_columns', None)
pd.set_option('display.float_format', lambda x: '%.3f' % x)
# Section 1. Load dataset
df = pd.read_csv('WorldEnergy.csv')

# Section 2. Filter North America
df_na = df[df['country'].isin(['United States', 'Canada', 'Mexico'])]
# Select relevant columns
df_na = df_na[['country', 'year', 'gdp', 'gas_production']]

# Section 3. Basic EDA
print("First 5 rows:")
print(df_na.head())
print("\nInfo:")
print(df_na.info())
print("\nMissing values:")
print(df_na.isnull().sum())
print("Missing value percentage (US, Canada, Mexico):\n",(df[df['country'].isin(['United States','Canada','Mexico'])][['country','year','gdp','gas_production']].isnull().mean()*100).round(2))

# Section 4. Handle missing values
df_na['gdp'] = df_na['gdp'].fillna(df_na['gdp'].mean())
df_na['gas_production'] = df_na['gas_production'].fillna(df_na['gas_production'].mean())

# Section 5. Winsorize (IQR capping)
def cap_outliers_iqr(df, cols):
    df_cap = df.copy()
    for col in cols:
        Q1 = df_cap[col].quantile(0.25)
        Q3 = df_cap[col].quantile(0.75)
        IQR = Q3 - Q1
        lower = Q1 - 1.5 * IQR
        upper = Q3 + 1.5 * IQR
        # cap values instead of removing
        df_cap[col] = np.where(df_cap[col] < lower, lower, df_cap[col])
        df_cap[col] = np.where(df_cap[col] > upper, upper, df_cap[col])
        print(f"{col} capped to [{lower:.3f}, {upper:.3f}]")
    return df_cap
df_na_clean = cap_outliers_iqr(df_na, ['gdp', 'gas_production'])

# Section 6. Create Gas Level (3 groups)
df_na_clean['gas_level'] = pd.qcut(
    df_na_clean['gas_production'],
    q=3,
    labels=['Low', 'Medium', 'High']
)
print("\nGas level distribution:")
print(df_na_clean['gas_level'].value_counts())

# Section 7. Summary statistics
print("\nSummary statistics:")
print(df_na_clean.describe())
print("\nGDP by country:")
print(df_na_clean.groupby('country', observed=True)['gdp'].mean())
print("\nGDP by gas level:")
print(df_na_clean.groupby('gas_level', observed=True)['gdp'].mean())

# Section 8. Visualization
# Boxplot: GDP by country
sns.boxplot(x='country', y='gdp', data=df_na_clean)
plt.title('GDP Distribution by Country')
plt.show()

# Boxplot: GDP by gas level
sns.boxplot(x='gas_level', y='gdp', data=df_na_clean)
plt.title('GDP Distribution by Gas Level')
plt.show()

# Boxplot: Two-way style
sns.boxplot(x='country', y='gdp', hue='gas_level', data=df_na_clean)
plt.title('GDP by Country and Gas Level')
plt.show()

# Line plot 
plt.figure(figsize=(10,5))
sns.lineplot(x='year', y='gas_production', hue='country', data=df_na_clean)
plt.title('Natural Gas Production Trend by Country (1900-2024)')
plt.xlabel('Year')
plt.ylabel('Gas Production')
plt.show()

# Scatter plot
sns.scatterplot(x='gas_production', y='gdp', hue='country', data=df_na_clean)
plt.title('Gas Production vs GDP')
plt.show()

# Section 9. Correlation
# Correlation Heatmap 
plt.figure(figsize=(8,6))
corr = df_na_clean[['gdp', 'gas_production', 'year']].corr()
sns.heatmap(corr, annot=True, cmap='coolwarm', fmt='.3f')
plt.title('Correlation Heatmap')
plt.show()
print("\nCorrelation:")
print(df_na_clean[['gdp', 'gas_production']].corr())

# Section 10. Final Summary
summary = {
    "Total Records": len(df_na_clean),
    "Mean GDP": round(df_na_clean['gdp'].mean(), 2),
    "Mean Gas Production": round(df_na_clean['gas_production'].mean(), 2),
    "GDP-Gas Correlation": round(df_na_clean['gdp'].corr(df_na_clean['gas_production']), 3)
}
print("\nSummary:")
print(pd.DataFrame(summary.items(), columns=["Metric", "Value"]))

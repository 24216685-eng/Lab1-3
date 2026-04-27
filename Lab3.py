# How does natural gas production level affect GDP in North America?

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import statsmodels.api as sm
from statsmodels.formula.api import ols
from scipy import stats
from statsmodels.stats.multicomp import pairwise_tukeyhsd

# 1. Load dataset
df = pd.read_csv('WorldEnergy.csv')

# 2. Filter North America
df_na = df[df['country'].isin(['United States', 'Canada', 'Mexico'])]
df_na = df_na[['country', 'year', 'gdp', 'gas_production']]

# 3. Handle missing values
df_na['gdp'] = df_na['gdp'].fillna(df_na['gdp'].mean())
df_na['gas_production'] = df_na['gas_production'].fillna(df_na['gas_production'].mean())

# 4. Handle outliers (IQR cap)
def cap_outliers_iqr(df, cols):
    df_cap = df.copy()
    for col in cols:
        Q1 = df_cap[col].quantile(0.25)
        Q3 = df_cap[col].quantile(0.75)
        IQR = Q3 - Q1
        lower = Q1 - 1.5 * IQR
        upper = Q3 + 1.5 * IQR
        df_cap[col] = np.where(df_cap[col] < lower, lower, df_cap[col])
        df_cap[col] = np.where(df_cap[col] > upper, upper, df_cap[col])
    return df_cap
df_na = cap_outliers_iqr(df_na, ['gdp', 'gas_production'])

# 5. Create gas level groups
df_na['gas_level'] = pd.qcut(
    df_na['gas_production'],
    q=3,
    labels=['Low', 'Medium', 'High']
)
# remove any NA group
df_na = df_na.dropna(subset=['gas_level'])

# 6. Boxplot
sns.boxplot(x='gas_level', y='gdp', data=df_na)
plt.title('GDP by Gas Production Level')
plt.show()

# 7. One-Way ANOVA
model_1way = ols('gdp ~ C(gas_level)', data=df_na).fit()
anova_table = sm.stats.anova_lm(model_1way, typ=2)
print("\nOne-Way ANOVA Result:")
print(anova_table)

# 8. Tukey HSD Post-hoc Test
tukey = pairwise_tukeyhsd(
    df_na['gdp'],
    df_na['gas_level'],
    alpha=0.05
)
print("\nTukey HSD Test:")
print(tukey)

# 9. Normality Test (Shapiro-Wilk)
shapiro_test = stats.shapiro(model_1way.resid)
print("\nShapiro-Wilk Test (Residuals):")
print(shapiro_test)

# 10. Homogeneity Test (Levene)
low = df_na.loc[df_na['gas_level'] == 'Low', 'gdp'].dropna()
medium = df_na.loc[df_na['gas_level'] == 'Medium', 'gdp'].dropna()
high = df_na.loc[df_na['gas_level'] == 'High', 'gdp'].dropna()
levene_test = stats.levene(low, medium, high)
print("\nLevene’s Test:")
print(levene_test)

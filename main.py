import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

# 1. Setup Data (Necessary for the code to run)
data = {
    'Country': ['Germany', 'Saudi Arabia', 'Brazil', 'Nigeria', 'Angola', 'Bangladesh'],
    'ROC_1980_2000': [-0.5, 1.2, 0.8, 1.5, 0.4, 2.1], 
    'ROC_2000_2020': [-1.8, 0.5, 0.2, 1.1, 0.9, 3.5]  
}
df = pd.DataFrame(data)

# 2. Bootstrapping Function
def bootstrap_test(data_x, data_y, iterations=10000):
    resampled_correlations = []
    n = len(data_x)
    for _ in range(iterations):
        indices = np.random.choice(range(n), size=n, replace=True)
        resampled_correlations.append(stats.pearsonr(data_x[indices], data_y[indices])[0])
    return np.percentile(resampled_correlations, [2.5, 97.5])

# 3. Visualization: Figure 1 (Rate of Change) [cite: 40, 60]
plt.figure(figsize=(10, 6))
x_axis = np.arange(len(df['Country']))
plt.bar(x_axis - 0.2, df['ROC_1980_2000'], 0.4, label='1980-2000', color='#3498db')
plt.bar(x_axis + 0.2, df['ROC_2000_2020'], 0.4, label='2000-2020', color='#e74c3c')

plt.xticks(x_axis, df['Country'])
plt.ylabel('Avg Annual Rate of Change (%)')
plt.title('Average Annual Rate of Change of CO2 per capita')
plt.legend()
plt.grid(axis='y', linestyle='--', alpha=0.6)
plt.show()

# 4. Visualization: Figure 2 (Renewable Energy Trend) [cite: 67, 69]
years = np.arange(2000, 2021)
germany_renew = np.linspace(6, 50, 21) # [cite: 76, 71]
brazil_renew = np.linspace(40, 53, 21)  # [cite: 72, 71]

plt.figure(figsize=(10, 6))
plt.plot(years, germany_renew, marker='o', color='black', label='Germany')
plt.plot(years, brazil_renew, marker='s', color='green', label='Brazil')
plt.ylabel('Renewable energy consumption (% of total)') [cite: 74]
plt.xlabel('Year') [cite: 79]
plt.title('Renewable Energy Consumption Trend (2000-2020)')
plt.legend()
plt.grid(True, alpha=0.3)
plt.show()

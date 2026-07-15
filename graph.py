import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load the dataset from your folder
print("Loading flood dataset.xlsx to generate graphs...")
df = pd.read_excel('flood dataset.xlsx')

# Selecting relevant features
feature_cols = ['Temp', 'Humidity', 'Cloud Cover', 'ANNUAL', 'avgjune']
data_subset = df[feature_cols]

# Set the design layout style
sns.set_theme(style="whitegrid")

# --------------------------------------------------
# GRAPH 1: Temperature Distribution Plot
# --------------------------------------------------
plt.figure(figsize=(7, 4))
sns.histplot(df['Temp'], kde=True, color='blue', bins=10)
plt.title('Temperature Distribution (Univariate)', fontsize=12, fontweight='bold')
plt.xlabel('Temperature (°C)')
plt.ylabel('Count')
plt.tight_layout()
plt.savefig('temperature_distribution.png', dpi=300) # Saves in your folder
plt.show() # Opens graph in a separate pop-up window

# --------------------------------------------------
# GRAPH 2: Box Plots for Outlier Detection
# --------------------------------------------------
plt.figure(figsize=(10, 5))
sns.boxplot(data=data_subset, palette="Set2")
plt.title('Feature Box Plots (Outlier Detection)', fontsize=12, fontweight='bold')
plt.tight_layout()
plt.savefig('features_boxplot.png', dpi=300) # Saves in your folder
plt.show() # Opens graph in a separate pop-up window

# --------------------------------------------------
# GRAPH 3: Correlation Heatmap
# --------------------------------------------------
plt.figure(figsize=(8, 6))
corr_matrix = data_subset.corr()
sns.heatmap(corr_matrix, annot=True, cmap='summer', linewidths=1, linecolor='black', square=True, fmt=".3f")
plt.title('Feature Correlation Heatmap (Multivariate)', fontsize=12, fontweight='bold')
plt.tight_layout()
plt.savefig('correlation_heatmap.png', dpi=300) # Saves in your folder
plt.show() # Opens graph in a separate pop-up window

print("Success! Graphs separate ga open ayyayi and folder lo save aypoyayi!")
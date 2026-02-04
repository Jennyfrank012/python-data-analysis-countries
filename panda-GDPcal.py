import pandas as pd

data = pd.read_csv(r"C:\Users\ADMIN\OneDrive\Documents\ds\CountriesSD.csv")

# Explore data
print(data.head())
data.info()
print(data.describe())

# Basic statistics
print("Mean:\n", data.mean(numeric_only=True))
print("Median:\n", data.median(numeric_only=True))
print("Mode:\n", data.mode(numeric_only=True).iloc[0])
print("Standard Deviation:\n", data.std(numeric_only=True))

# Correlation
print("Correlation Matrix:\n", data.corr(numeric_only=True))

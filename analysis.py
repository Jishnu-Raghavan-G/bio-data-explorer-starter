import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("sample_data.csv")

# Show basic info
print("First 5 rows:")
print(df.head())

print("\nColumns:")
print(df.columns)

print("\nBasic statistics:")
print(df.describe())

# Simple plot
df.groupby("gene")["expression"].mean().plot(kind="bar")
plt.title("Gene Expression Levels")
plt.xlabel("Gene")
plt.ylabel("Expression")
plt.show()

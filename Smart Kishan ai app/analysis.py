
import pandas as pd

# Load the crop dataset
df = pd.read_csv("data/Crop_recommendation.csv")

print("\n===== SMARTKISAN DATASET ANALYSIS =====")

print("\nDataset Shape:")
print(df.shape)

print("\nFirst 5 Records:")
print(df.head())

print("\nColumn Names:")
print(df.columns.tolist())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:")
print(df.duplicated().sum())

print("\nNumber of Different Crops:")
print(df["label"].nunique())

print("\nCrop Distribution:")
print(df["label"].value_counts())

print("\n===== ANALYSIS COMPLETED =====")



import matplotlib.pyplot as plt
import seaborn as sns

# 1. Crop distribution chart
plt.figure(figsize=(12, 7))

sns.countplot(
    data=df,
    y="label",
    order=df["label"].value_counts().index
)


plt.title("SmartKisan - Crop Distribution")
plt.xlabel("Number of Records")
plt.ylabel("Crop Name")
plt.tight_layout()
plt.show()

# 2. Feature correlation heatmap
plt.figure(figsize=(10, 7))

correlation = df.drop(columns=["label"]).corr()

sns.heatmap(
    correlation,
    annot=True,
    cmap="YlGn",
    fmt=".2f"
)

plt.title("Soil and Weather Feature Correlation")
plt.tight_layout()
plt.show()

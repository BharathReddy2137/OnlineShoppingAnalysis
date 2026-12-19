
import pandas as pd
import numpy as np
import os

# Load original dataset
input_file = "dataset/online_shoppers_intention.csv"

df = pd.read_csv(input_file)

print("ORIGINAL DATASET")
print("Shape:", df.shape)

# 1. Handle missing values
print("\nMissing values:")
print(df.isnull().sum())

for column in df.columns:
    if df[column].isnull().any():
        if df[column].dtype == "object":
            df[column] = df[column].fillna(df[column].mode()[0])
        else:
            df[column] = df[column].fillna(df[column].median())

# 2. Remove duplicate records
before = len(df)
df = df.drop_duplicates()
print("\nDuplicates removed:", before - len(df))

# 3. Correct inconsistent text values
for column in df.select_dtypes(include="object").columns:
    df[column] = df[column].str.strip()

# 4. Detect outliers using IQR
numeric_columns = df.select_dtypes(include=np.number).columns

outlier_report = {}

for column in numeric_columns:
    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)
    IQR = Q3 - Q1

    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR

    count = ((df[column] < lower) | (df[column] > upper)).sum()
    outlier_report[column] = count

print("\nOutlier counts:")
print(outlier_report)

# 5. Encode categorical columns
df = pd.get_dummies(
    df,
    columns=["Month", "VisitorType"],
    drop_first=False,
    dtype=int
)

# Save cleaned dataset
os.makedirs("dataset", exist_ok=True)

df.to_csv("dataset/cleaned_data.csv", index=False)

print("\nCLEANING COMPLETED")
print("Cleaned shape:", df.shape)
print("Saved: dataset/cleaned_data.csv")

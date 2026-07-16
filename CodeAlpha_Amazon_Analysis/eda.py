# ==========================================================
# AMAZON SALES DATA ANALYSIS (EDA)
# CodeAlpha Internship Project
# ==========================================================

import pandas as pd
import matplotlib.pyplot as plt
import os

print("=" * 70)
print("           AMAZON SALES DATA ANALYSIS PROJECT")
print("=" * 70)

# ==========================================================
# LOAD DATASET
# ==========================================================

current_folder = os.path.dirname(os.path.abspath(__file__))
csv_file = os.path.join(current_folder, "amazon.csv")

if not os.path.exists(csv_file):
    print("\nERROR : amazon.csv file not found!")
    print("\nPlace amazon.csv inside CodeAlpha_Amazon_Analysis folder.")
    exit()

df = pd.read_csv(csv_file)

print("\nDataset Loaded Successfully!")
print("=" * 70)

# ==========================================================
# BASIC INFORMATION
# ==========================================================

print("\nDataset Shape")
print(df.shape)

print("\nRows :", df.shape[0])
print("Columns :", df.shape[1])

print("\nColumn Names\n")

for column in df.columns:
    print(column)

print("\n" + "=" * 70)

# ==========================================================
# DATA TYPES
# ==========================================================

print("\nColumn Data Types\n")

print(df.dtypes)

print("\n" + "=" * 70)

# ==========================================================
# FIRST 5 ROWS
# ==========================================================

print("\nFirst Five Records\n")

print(df.head())

print("\n" + "=" * 70)

# ==========================================================
# LAST 5 ROWS
# ==========================================================

print("\nLast Five Records\n")

print(df.tail())

print("\n" + "=" * 70)
# ==========================================================
# MISSING VALUES
# ==========================================================

print("\n" + "=" * 70)
print("MISSING VALUES ANALYSIS")
print("=" * 70)

missing = df.isnull().sum()

print(missing)

print("\nTotal Missing Values :", missing.sum())

# ==========================================================
# DUPLICATE VALUES
# ==========================================================

print("\n" + "=" * 70)
print("DUPLICATE VALUES")
print("=" * 70)

duplicates = df.duplicated().sum()

print("Duplicate Rows :", duplicates)

# ==========================================================
# REMOVE DUPLICATES
# ==========================================================

df = df.drop_duplicates()

print("\nDataset Shape After Removing Duplicates")

print(df.shape)

# ==========================================================
# NUMERICAL COLUMNS CLEANING
# ==========================================================

df["discounted_price"] = (
    df["discounted_price"]
    .astype(str)
    .str.replace("₹", "", regex=False)
    .str.replace(",", "", regex=False)
)

df["actual_price"] = (
    df["actual_price"]
    .astype(str)
    .str.replace("₹", "", regex=False)
    .str.replace(",", "", regex=False)
)

df["discount_percentage"] = (
    df["discount_percentage"]
    .astype(str)
    .str.replace("%", "", regex=False)
)

df["rating"] = pd.to_numeric(df["rating"], errors="coerce")
df["discounted_price"] = pd.to_numeric(df["discounted_price"], errors="coerce")
df["actual_price"] = pd.to_numeric(df["actual_price"], errors="coerce")
df["discount_percentage"] = pd.to_numeric(df["discount_percentage"], errors="coerce")

# ==========================================================
# REMOVE NULL VALUES
# ==========================================================

df = df.dropna()

print("\nDataset Shape After Cleaning")

print(df.shape)

# ==========================================================
# BASIC STATISTICS
# ==========================================================

print("\n" + "=" * 70)
print("BASIC STATISTICS")
print("=" * 70)

print(df.describe())

# ==========================================================
# CATEGORY ANALYSIS
# ==========================================================

print("\n" + "=" * 70)
print("TOP 10 PRODUCT CATEGORIES")
print("=" * 70)

top_categories = df["category"].value_counts().head(10)

print(top_categories)

# ==========================================================
# RATING ANALYSIS
# ==========================================================

print("\nAverage Rating :", round(df["rating"].mean(),2))

print("Highest Rating :", df["rating"].max())

print("Lowest Rating :", df["rating"].min())

# ==========================================================
# PRICE ANALYSIS
# ==========================================================

print("\nAverage Selling Price : ₹", round(df["discounted_price"].mean(),2))

print("Average Actual Price : ₹", round(df["actual_price"].mean(),2))

print("Highest Selling Price : ₹", df["discounted_price"].max())

print("Lowest Selling Price : ₹", df["discounted_price"].min())

print("\n" + "=" * 70)
print("PART 2 COMPLETED SUCCESSFULLY")
print("=" * 70)
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import os

# -------------------------------------------------
# Load Dataset
# -------------------------------------------------

current_folder = os.path.dirname(os.path.abspath(__file__))
csv_file = os.path.join(current_folder, "amazon.csv")

df = pd.read_csv(csv_file)

# -------------------------------------------------
# Data Cleaning
# -------------------------------------------------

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

df["discounted_price"] = pd.to_numeric(df["discounted_price"], errors="coerce")
df["actual_price"] = pd.to_numeric(df["actual_price"], errors="coerce")
df["discount_percentage"] = pd.to_numeric(df["discount_percentage"], errors="coerce")
df["rating"] = pd.to_numeric(df["rating"], errors="coerce")

df = df.dropna()

print("Dataset Loaded Successfully")
print("Total Products :", len(df))

# -------------------------------------------------
# Create Graph Folder
# -------------------------------------------------

graph_folder = os.path.join(current_folder, "graphs")

if not os.path.exists(graph_folder):
    os.makedirs(graph_folder)
# ==========================================================
# GRAPH 1 : TOP 10 PRODUCT CATEGORIES
# ==========================================================

top_categories = df["category"].value_counts().head(10)

plt.figure(figsize=(14,7))

top_categories.plot(
    kind="bar",
    edgecolor="black"
)

plt.title("Top 10 Amazon Product Categories", fontsize=16)
plt.xlabel("Category")
plt.ylabel("Number of Products")
plt.xticks(rotation=75)

plt.tight_layout()

plt.savefig(os.path.join(graph_folder, "top_categories.png"))

plt.show()

# ==========================================================
# GRAPH 2 : RATING DISTRIBUTION
# ==========================================================

plt.figure(figsize=(10,6))

plt.hist(
    df["rating"],
    bins=20,
    edgecolor="black"
)

plt.title("Rating Distribution", fontsize=16)
plt.xlabel("Ratings")
plt.ylabel("Number of Products")

plt.tight_layout()

plt.savefig(os.path.join(graph_folder, "rating_distribution.png"))

plt.show()

print("\n✓ Graph 1 Saved : top_categories.png")
print("✓ Graph 2 Saved : rating_distribution.png")
# ==========================================================
# GRAPH 3 : DISCOUNTED PRICE DISTRIBUTION
# ==========================================================

plt.figure(figsize=(10,6))

plt.hist(
    df["discounted_price"],
    bins=30,
    edgecolor="black"
)

plt.title("Discounted Price Distribution", fontsize=16)
plt.xlabel("Discounted Price (₹)")
plt.ylabel("Number of Products")

plt.tight_layout()

plt.savefig(os.path.join(graph_folder, "discounted_price_distribution.png"))

plt.show()

# ==========================================================
# GRAPH 4 : PRICE BOX PLOT
# ==========================================================

plt.figure(figsize=(8,6))

plt.boxplot(
    df["discounted_price"].dropna(),
    vert=True
)

plt.title("Box Plot of Discounted Price", fontsize=16)
plt.ylabel("Price (₹)")

plt.tight_layout()

plt.savefig(os.path.join(graph_folder, "price_boxplot.png"))

plt.show()

# ==========================================================
# GRAPH 5 : ACTUAL PRICE VS DISCOUNTED PRICE
# ==========================================================

plt.figure(figsize=(10,6))

plt.scatter(
    df["actual_price"],
    df["discounted_price"],
    alpha=0.5
)

plt.title("Actual Price vs Discounted Price", fontsize=16)
plt.xlabel("Actual Price (₹)")
plt.ylabel("Discounted Price (₹)")

plt.tight_layout()

plt.savefig(os.path.join(graph_folder, "price_scatter.png"))

plt.show()

print("\n======================================")
print("All Graphs Created Successfully!")
print("Graphs are saved inside the 'graphs' folder.")
print("======================================")
# ==========================================================
# GRAPH 6 : TOP 10 HIGHEST RATED PRODUCTS
# ==========================================================

top_rated = df.sort_values(by="rating", ascending=False).head(10)

plt.figure(figsize=(14,7))

plt.bar(
    top_rated["product_name"],
    top_rated["rating"]
)

plt.title("Top 10 Highest Rated Products", fontsize=16)
plt.xlabel("Product Name")
plt.ylabel("Rating")
plt.xticks(rotation=90)

plt.tight_layout()

plt.savefig(os.path.join(graph_folder, "top_rated_products.png"))

plt.show()

# ==========================================================
# GRAPH 7 : DISCOUNT PERCENTAGE
# ==========================================================

plt.figure(figsize=(10,6))

plt.hist(
    df["discount_percentage"],
    bins=20,
    edgecolor="black"
)

plt.title("Discount Percentage Distribution", fontsize=16)
plt.xlabel("Discount Percentage")
plt.ylabel("Number of Products")

plt.tight_layout()

plt.savefig(os.path.join(graph_folder, "discount_distribution.png"))

plt.show()

# ==========================================================
# FINAL SUMMARY
# ==========================================================
print("\n" + "=" * 60)
print(" AMAZON SALES VISUALIZATION COMPLETED ")
print("=" * 60)

print(f"Total Products       : {len(df)}")
print(f"Total Categories     : {df['category'].nunique()}")
print(f"Average Rating       : {round(df['rating'].mean(),2)}")
print(f"Average Selling Price: ₹ {round(df['discounted_price'].mean(),2)}")
print(f"Average Actual Price : ₹ {round(df['actual_price'].mean(),2)}")

print("\nGraphs Saved Successfully Inside 'graphs' Folder.")
print("\nProject Completed Successfully!")
print("=" * 60)
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Load Dataset
data = pd.read_csv(r"C:\Users\Admin\Downloads\daily.csv")

print("Original Dataset:")
print(data.head())
print("\nMissing Values:")
print(data.isnull().sum())
print("\nShape of Data:")
print(data.shape)
print("\nDataset Information:")
data.info()

print("\nDuplicate Records:")
print(data.duplicated().sum())

# Remove duplicates
data = data.drop_duplicates()

# Clean column names
data.columns = data.columns.str.strip()

print("\nColumn Names:")
print(data.columns)

# Clean text columns
text_columns = data.select_dtypes(include=["object"]).columns

for column in text_columns:
    data[column] = data[column].astype(str).str.strip()

print("\nText Columns Cleaned Successfully!")

# Fill missing values
if "country" in data.columns:
    data["country"] = data["country"].fillna("Unknown")

if "countries" in data.columns:
    data["countries"] = data["countries"].fillna("Unknown")

if "also_in" in data.columns:
    data["also_in"] = data["also_in"].fillna("Not Available")

# Convert date
data["date"] = pd.to_datetime(data["date"], errors="coerce")

print("\nMissing Values After Cleaning:")
print(data.isnull().sum())
print("\nShape After Cleaning:")
print(data.shape)
data["followers_millions"] = data["followers"] / 1000000
data["year"] = data["date"].dt.year
data["month"] = data["date"].dt.month
data["day"] = data["date"].dt.day

data["follower_category"] = pd.cut(
    data["followers"],
    bins=[0, 100000, 200000, 500000, 1000000, float("inf")],
    labels=["Low", "Medium", "High", "Very High", "Extreme"]
)

if "category" in data.columns:
    data["category_code"] = data["category"].astype("category").cat.codes

print("\nTransformed Dataset:")
print(data.head())

# Save files
data.to_csv(
    r"C:\Users\Admin\Downloads\cleaned_daily.csv",
    index=False
)

data.to_csv(
    r"C:\Users\Admin\Downloads\transformed_daily.csv",
    index=False
)

print("\nFiles Saved Successfully!")

# -----------------------------
# STATISTICAL ANALYSIS
# -----------------------------

print("\n--- FOLLOWERS STATISTICS ---")
print(data["followers"].describe())

print("\nMean Followers:")
print(data["followers"].mean())

print("\nMedian Followers:")
print(data["followers"].median())

print("\nMaximum Followers:")
print(data["followers"].max())

print("\nMinimum Followers:")
print(data["followers"].min())

# Top 10 Users
top_users = data.nlargest(10, "followers")

print("\n--- TOP 10 USERS ---")
print(top_users[["username", "followers"]])

# Rank Analysis
print("\n--- RANK ANALYSIS ---")
print("Average Rank:", data["rank"].mean())
print("Best Rank:", data["rank"].min())
print("Lowest Rank:", data["rank"].max())

# User Analysis
print("\n--- USER FOLLOWERS ANALYSIS ---")
user_analysis = data.groupby(
    "username"
)["followers"].mean()

print(
    user_analysis.sort_values(
        ascending=False
    ).head(10)
)

# Correlation
numeric_data = data.select_dtypes(include=np.number)

print("\n--- CORRELATION MATRIX ---")
print(numeric_data.corr())
plt.figure(figsize=(10,5))
plt.bar(
    top_users["username"],
    top_users["followers"],
    color="skyblue"
)
plt.title("Top 10 Users Based on Followers")
plt.xlabel("Username")
plt.ylabel("Followers")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
daily_followers = data.groupby(
    "date"
)["followers"].mean()
plt.figure(figsize=(10,5))
plt.plot(
    daily_followers.index,
    daily_followers.values,
    marker="o"
)
plt.title("Average Followers Over Time")
plt.xlabel("Date")
plt.ylabel("Average Followers")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
plt.figure(figsize=(8,5))
plt.hist(
    data["followers"].dropna(),
    bins=10,
    color="orange"
)
plt.title("Followers Distribution")
plt.xlabel("Followers")
plt.ylabel("Frequency")
plt.show()
plt.figure(figsize=(8,8))
data["follower_category"].value_counts().plot(
    kind="pie",
    autopct="%1.1f%%"
)
plt.title("Follower Category Distribution")
plt.ylabel("")
plt.show()
plt.figure(figsize=(8,5))
plt.scatter(
    data["rank"],
    data["followers"],
    color="green"
)

plt.title("Rank vs Followers")
plt.xlabel("Rank")
plt.ylabel("Followers")
plt.show()
plt.figure(figsize=(8,5))
plt.boxplot(data["followers"])
plt.title("Followers Box Plot")
plt.ylabel("Followers")
plt.show()
plt.figure(figsize=(10,5))
plt.fill_between(
    daily_followers.index,
    daily_followers.values,
    color="lightblue"
)
plt.title("Followers Trend Area Chart")
plt.xlabel("Date")
plt.ylabel("Followers")
plt.show()

# 8. Heatmap
plt.figure(figsize=(8,6))

sns.heatmap(
    numeric_data.corr(),
    annot=True,
    cmap="coolwarm"
)

plt.title("Correlation Heatmap")
plt.show()

# -----------------------------
# FINAL SUMMARY
# -----------------------------

print("\n--- FINAL DATA ANALYSIS ---")

print("Total Records:",
      len(data))

print("Total Users:",
      data["username"].nunique())

print("Average Followers:",
      data["followers"].mean())

print("Highest Followers:",
      data["followers"].max())

print("Lowest Followers:",
      data["followers"].min())

print("\nData Analysis Completed Successfully!")

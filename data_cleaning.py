import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
data = pd.read_csv(r"C:\Users\Admin\Downloads\daily.csv")
print("Original Dataset:")
print(data)
print("\nMissing Values:")
print(data.isnull().sum())
print("\nShape of Data:")
print(data.shape)
print("\nDataset Information:")
data.info()
print("\nDuplicate Records:")
print(data.duplicated().sum())
data = data.drop_duplicates()
data.columns = data.columns.str.strip()

print("\nColumn Names:")
print(data.columns)
text_columns = data.select_dtypes(include=["object"]).columns
print("\nText Columns:")
print(text_columns)
for column in text_columns:
    data[column] = data[column].astype(str).str.strip()
print("\nText Columns Cleaned Successfully!")
if "country" in data.columns:
    data["country"] = data["country"].fillna("Unknown")
if "countries" in data.columns:
    data["countries"] = data["countries"].fillna("Unknown")
if "also_in" in data.columns:
    data["also_in"] = data["also_in"].fillna("Not Available")
data["date"] = pd.to_datetime(data["date"], errors="coerce")
print("\nMissing Values After Cleaning:")
print(data.isnull().sum())
print("\nCleaned Dataset:")
print(data.head())

print("\nShape After Cleaning:")
print(data.shape)

print("\nDataset Cleaned Successfully!")
# DATA TRANSFORMATION
data["followers_millions"] = data["followers"] / 1000000
print("\nFollowers in Millions:")
print(data["followers_millions"])
data["year"] = data["date"].dt.year
data["month"] = data["date"].dt.month
data["day"] = data["date"].dt.day
print("\nYear, Month, Day:")
print(data[["year", "month", "day"]].head())
data["follower_category"] = pd.cut(
    data["followers"],
    bins=[0, 100000, 200000, 500000, 1000000, float("inf")],
    labels=["low", "medium", "high", "very high", "extreme"]
)
print("\nFollower Category:")
print(data["follower_category"])
if "category" in data.columns:
    data["category_code"] = data["category"].astype("category").cat.codes

    print("\nCategory Codes:")
    print(data["category_code"])
print("\nTransformed Dataset:")
print(data.head())
print("\nFinal Dataset Information:")
data.info()
data.to_csv(r"C:\Users\Admin\Downloads\cleaned_daily.csv", index=False)
data.to_csv(r"C:\Users\Admin\Downloads\transformed_daily.csv", index=False)
print("\nDataset Transformed Successfully!")
print("Files Saved:")
print("1. cleaned_daily.csv")
print("2. transformed_daily.csv")
print("\n--- STATISTICAL ANALYSIS ---")
print("\nFollowers Statistics:")
print(data["followers"].describe())
print("\nMean Followers:")
print(data["followers"].mean())
print("\nMedian Followers:")
print(data["followers"].median())
print("\nMaximum Followers:")
print(data["followers"].max())
print("\nMinimum Followers:")
print(data["followers"].min())
print("\n--- TOP 10 USERS ---")
top_users = data.nlargest(10, "followers")
print(top_users[["username", "followers"]])
print("\n--- RANK ANALYSIS ---")
print("Average Rank:", data["rank"].mean())
print("Best Rank:", data["rank"].min())
print("Lowest Rank:", data["rank"].max())
print("\n--- USER FOLLOWERS ANALYSIS ---")
user_analysis = data.groupby("username")["followers"].mean()

print(user_analysis.sort_values(ascending=False).head(10))


# 5. Correlation Analysis
print("\n--- CORRELATION ---")

numeric_data = data.select_dtypes(include=np.number)

print(numeric_data.corr())


# 6. Data Visualization

# Bar Chart - Top 10 Users
plt.figure(figsize=(10, 5))

plt.bar(top_users["username"], top_users["followers"])

plt.title("Top 10 Users Based on Followers")
plt.xlabel("Username")
plt.ylabel("Followers")
plt.xticks(rotation=45)

plt.tight_layout()
plt.show()


# Line Chart - Followers Over Time
plt.figure(figsize=(10, 5))

daily_followers = data.groupby("date")["followers"].mean()
plt.plot(daily_followers.index, daily_followers.values)
plt.title("Average Followers Over Time")
plt.xlabel("Date")
plt.ylabel("Average Followers")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
plt.figure(figsize=(8, 5))
plt.hist(data["followers"].dropna(), bins=10)
plt.title("Followers Distribution")
plt.xlabel("Followers")
plt.ylabel("Frequency")
plt.show()
print("\n--- FINAL DATA ANALYSIS ---")
print("Total Records:", len(data))
print("Total Users:", data["username"].nunique())
print("Average Followers:", data["followers"].mean())
print("Highest Followers:", data["followers"].max())
print("Lowest Followers:", data["followers"].min())
print("\nData Analysis Completed Successfully!")


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Load Dataset
data = pd.read_csv(r"C:\Users\Admin\Downloads\daily.csv")

print("\n========== BUSINESS INSIGHTS ==========")

# 1. Total Users
total_users = data["username"].nunique()
print("\n1. Total Users:")
print("Total number of users:", total_users)
# 2. Total Followers
total_followers = data["followers"].sum()
print("\n2. Total Followers:")
print("Total followers:", total_followers)
# 3. Average Followers
average_followers = data["followers"].mean()
print("\n3. Average Followers:")
print("Average followers per record:", round(average_followers, 2))
# 4. Highest Follower User
top_user = data.loc[data["followers"].idxmax()]
print("\n4. Top Performing User:")
print("Username:", top_user["username"])
print("Followers:", top_user["followers"])
lowest_user = data.loc[data["followers"].idxmin()]
print("\n5. Lowest Follower User:")
print("Username:", lowest_user["username"])
print("Followers:", lowest_user["followers"])
# 6. Country-wise Business Insights
if "countries" in data.columns:
    print("\n6. Country-wise Analysis:")
    country_analysis = data.groupby("countries")["followers"].sum()
    print(country_analysis.sort_values(ascending=False))
# 7. Follower Category Analysis
if "follower_category" in data.columns:
    print("\n7. Follower Category Analysis:")
    category_analysis = data["follower_category"].value_counts()
    print(category_analysis)
if "rank" in data.columns:
    print("\n8. Rank Analysis:")
    print("Best Rank:", data["rank"].min())
    print("Average Rank:", round(data["rank"].mean(), 2))
print("\n========== BUSINESS RECOMMENDATIONS ==========")
print("1. Focus on users with high follower counts.")
print("2. Identify countries with the highest follower engagement.")
print("3. Monitor follower growth regularly.")
print("4. Study successful users to understand their performance.")
print("5. Improve strategies for users with low follower counts.")
print("\nBusiness Insights Generated Successfully!")

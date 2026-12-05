import streamlit as st
import pandas as pd
import plotly.express as px
st.set_page_config(
    page_title="My dashboard",
    page_icon=" bar",
    layout="wide"
)

data=pd.read_csv(r"C:\Users\Admin\Downloads\daily.csv")
data.columns=data.columns.str.strip()
st.title("Instagram Analysis Dashboard")
st.markdown("Social Media Followers Performance Analysis")
st.sidebar.header("Filters")
if "countries" in data.columns:
    countries=data["countries"].dropna().unique()
    selected_country=st.sidebar.multiselect("Select Countries",countries,default=list(countries))
    data=data[data["countries"].isin(selected_country)]
total_users=data["username"].nunique()
total_followers=data["followers"].sum()
average_followers=data["followers"].mean()
top_user=data.loc[data["followers"].idxmax(),"username"] if not data.empty else "N/A"
col1,col2,col3,col4=st.columns(4)
col1.metric("Total Users", total_users)
col2.metric("Total Followers", f"{total_followers:,.0f}")
col3.metric("Average Followers", f"{average_followers:,.0f}" if pd.notna(average_followers) else "0")
col4.metric("Top User", top_user)

st.divider()

# Top 10 Users
st.subheader("🏆 Top 10 Users")

top_users = data.nlargest(10, "followers")

fig1 = px.bar(
    top_users,
    x="username",
    y="followers",
    color="followers",
    title="Top 10 Users by Followers"
)

st.plotly_chart(fig1, use_container_width=True)

# Followers Trend
st.subheader("📈 Followers Trend")

if "date" in data.columns:
    data["date"] = pd.to_datetime(data["date"], errors="coerce")

    trend = data.groupby("date")["followers"].mean().reset_index()

    fig2 = px.line(
        trend,
        x="date",
        y="followers",
        markers=True,
        title="Average Followers Over Time"
    )

    st.plotly_chart(fig2, use_container_width=True)

# Country Analysis
if "countries" in data.columns:
    st.subheader("🌍 Country Analysis")

    country_data = data.groupby("countries")["followers"].sum().reset_index()

    fig3 = px.pie(
        country_data,
        names="countries",
        values="followers",
        title="Followers by Country"
    )

    st.plotly_chart(fig3, use_container_width=True)

# Dataset Table
st.subheader("📋 Complete Dataset")

st.dataframe(data, use_container_width=True)

# Download option
csv = data.to_csv(index=False).encode("utf-8")

st.download_button(
    "Download Dashboard Data",
    csv,
    "dashboard_data.csv",
    "text/csv"
)
st.success("Business Dashboard Loaded Successfully!")

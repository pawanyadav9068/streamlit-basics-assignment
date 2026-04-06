import streamlit as st
import pandas as pd

# Title and subheader
st.title("Sales Summary App")
st.subheader("Filter sales data by category")

# Create hardcoded dataset
data = {
    "Product": ["Laptop", "Mobile", "Tablet", "Headphones", "Charger"],
    "Category": ["Electronics", "Electronics", "Electronics", "Accessories", "Accessories"],
    "Sales": [50000, 30000, 20000, 5000, 2000]
}

df = pd.DataFrame(data)

# Sidebar filter
st.sidebar.header("Filter Options")
category = st.sidebar.selectbox("Select Category", df["Category"].unique())

# Filter data
filtered_df = df[df["Category"] == category]

# Display filtered table
st.write("Filtered Data:")
st.dataframe(filtered_df)

# Line chart of sales
st.write("Sales Chart:")
st.line_chart(filtered_df["Sales"])
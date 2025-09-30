
import streamlit as st
import pandas as pd
import numpy as np

# Generate synthetic data
np.random.seed(42)
data = {
    "CustomerID": np.arange(1, 101),
    "Age": np.random.randint(18, 65, 100),
    "Gender": np.random.choice(["Male", "Female"], 100),
    "Location": np.random.choice(["Dubai", "Abu Dhabi", "Sharjah", "Ajman"], 100),
    "SalesAmount": np.random.randint(50, 1000, 100),
    "ProductCategory": np.random.choice(["Electronics", "Groceries", "Clothing", "Furniture"], 100)
}

df = pd.DataFrame(data)

# Streamlit app layout
st.title("Lulu UAE Sales Dashboard")
st.sidebar.header("Filter Options")

# Sidebar filters
age_filter = st.sidebar.slider("Select Age Range", 18, 65, (18, 65))
gender_filter = st.sidebar.multiselect("Select Gender", options=df["Gender"].unique(), default=df["Gender"].unique())
location_filter = st.sidebar.multiselect("Select Location", options=df["Location"].unique(), default=df["Location"].unique())
category_filter = st.sidebar.multiselect("Select Product Category", options=df["ProductCategory"].unique(), default=df["ProductCategory"].unique())

# Apply filters
filtered_df = df[
    (df["Age"] >= age_filter[0]) & (df["Age"] <= age_filter[1]) &
    (df["Gender"].isin(gender_filter)) &
    (df["Location"].isin(location_filter)) &
    (df["ProductCategory"].isin(category_filter))
]

st.subheader("Filtered Sales Data")
st.dataframe(filtered_df)

st.subheader("Summary Statistics")
st.write(filtered_df.describe())

st.subheader("Total Sales Amount")
st.metric(label="Total Sales", value=f"AED {filtered_df['SalesAmount'].sum():,.2f}")

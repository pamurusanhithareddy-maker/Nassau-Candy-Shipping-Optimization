import streamlit as st
import pandas as pd

# Page Configuration
st.set_page_config(
    page_title="Nassau Candy | Supply Chain Optimizer",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Header Section
st.title("Nassau Candy Distributor: Factory Reallocation & Shipping Optimizer")
st.markdown(
    "Decision-support dashboard evaluating factory-to-customer shipping routes "
    "to minimize transit distances, reduce lead times, and optimize freight costs."
)
st.divider()

# Load Datasets with Caching for Faster Performance
@st.cache_data
def load_data():
    orders_df = pd.read_csv("optimized_nassau_candy.csv")
    matrix_df = pd.read_csv("reallocation_matrix.csv")
    return orders_df, matrix_df

try:
    df, matrix = load_data()
except FileNotFoundError:
    st.error("Required data files ('optimized_nassau_candy.csv' or 'reallocation_matrix.csv') not found.")
    st.stop()

# Sidebar Filters
st.sidebar.header("Filter Controls")
available_regions = sorted(df["Region"].dropna().unique())
selected_regions = st.sidebar.multiselect(
    "Select Customer Region(s):",
    options=available_regions,
    default=available_regions
)

if not selected_regions:
    st.warning("Please select at least one region from the sidebar to view metrics.")
    st.stop()

filtered_df = df[df["Region"].isin(selected_regions)]
filtered_matrix = matrix[matrix["Region"].isin(selected_regions)]

# Executive KPI Summary
st.subheader("Executive Performance Summary")
avg_before = filtered_df["Current_Distance_Miles"].mean()
avg_after = filtered_df["Optimized_Distance_Miles"].mean()
distance_delta = ((avg_after - avg_before) / avg_before) * 100
total_savings = filtered_df["Estimated_Cost_Saved"].sum()

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Orders Analyzed", f"{len(filtered_df):,}")
col2.metric("Avg Distance (Current)", f"{avg_before:,.1f} mi")
col3.metric("Avg Distance (Optimized)", f"{avg_after:,.1f} mi", delta=f"{distance_delta:.1f}%", delta_color="inverse")
col4.metric("Estimated Freight Savings", f"${total_savings:,.2f}")

st.divider()

# Actionable Reallocation Table
st.subheader("Top High-Impact Factory Reallocation Recommendations")
st.dataframe(
    filtered_matrix.head(15),
    use_container_width=True,
    hide_index=True
)

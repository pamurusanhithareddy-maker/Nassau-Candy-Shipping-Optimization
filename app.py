import streamlit as st
import pandas as pd

st.set_page_config(page_title="Nassau Candy Optimization", layout="wide")
st.title("Nassau Candy Distributor: Factory Reallocation Optimizer")

df = pd.read_csv('optimized_nassau_candy.csv')
matrix = pd.read_csv('reallocation_matrix.csv')

region_filter = st.sidebar.multiselect("Select Customer Region:", options=df['Region'].unique(), default=df['Region'].unique())
filtered_df = df[df['Region'].isin(region_filter)]

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Orders", f"{len(filtered_df):,}")
col2.metric("Avg Distance Before", f"{filtered_df['Current_Distance_Miles'].mean():.1f} mi")
col3.metric("Avg Distance After", f"{filtered_df['Optimized_Distance_Miles'].mean():.1f} mi")
col4.metric("Total Cost Saved", f"${filtered_df['Estimated_Cost_Saved'].sum():,.2f}")

st.subheader("Top Factory Reallocation Recommendations")
filtered_matrix = matrix[matrix['Region'].isin(region_filter)]
st.dataframe(filtered_matrix.head(15), use_container_width=True)

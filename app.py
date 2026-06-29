import streamlit as st
import pandas as pd

# Load the data
df = pd.read_csv("data/expenses.csv")

# Title
st.title("Personal Expense Analyzer")

# Show the data
st.subheader("Expense Data")
st.write(df)

# Bar chart
st.subheader("Spending by Description")

st.bar_chart(df.groupby("description")["amount"].sum())
import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="Test App", layout="centered")
st.title("🎉 Streamlit is Working!")
st.success("Congratulations! Streamlit is successfully installed.")

# Create sample data
data = pd.DataFrame({
    "Customer": ["Alice", "Bob", "Charlie", "Diana"],
    "Tenure": [12, 24, 6, 36],
    "Monthly Charge": [70.5, 85.0, 65.5, 90.0],
    "Churn": ["No", "No", "Yes", "No"]
})

st.subheader("Sample Customer Data")
st.dataframe(data)

st.subheader("Churn Statistics")
churn_rate = (data["Churn"] == "Yes").mean() * 100
st.metric("Churn Rate", f"{churn_rate:.1f}%")

# Add a simple chart
chart_data = pd.DataFrame(
    np.random.randn(20, 3),
    columns=["Tenure", "Charges", "Satisfaction"]
)
st.line_chart(chart_data)

st.info("✅ If you can see this page, your installation is successful!")

import streamlit as st
import pandas as pd
import plotly.express as px
import matplotlib.pyplot as plt

# Page config
st.set_page_config(page_title="Customer Churn Analysis", layout="wide")

# Title
st.title("📞 Telecom Customer Churn Analysis Dashboard")
st.markdown("Analyzing factors that influence customer churn in telecom industry")

# Sidebar
st.sidebar.header("Filters & Controls")
uploaded_file = st.sidebar.file_uploader("Upload your dataset", type=['csv'])

# Load data
@st.cache_data
def load_data():
    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file)
    else:
        # Use default dataset
        df = pd.read_csv("data/Customer " \
        "churn.csv")
    return df

df = load_data()

# Show basic info
st.header("📋 Dataset Overview")
col1, col2, col3 = st.columns(3)
col1.metric("Total Customers", len(df))
col2.metric("Churn Rate", f"{df['Churn'].value_counts(normalize=True)['Yes']*100:.1f}%")
col3.metric("Features", len(df.columns))

if st.checkbox("Show Sample Data"):
    st.dataframe(df.head(10))

# Interactive Analysis
st.header("🔍 Interactive Analysis")
col1, col2 = st.columns(2)

with col1:
    # Churn by Contract Type
    st.subheader("Churn by Contract Type")
    fig1 = px.bar(df.groupby('Contract')['Churn'].value_counts(normalize=True).unstack()*100,
                 barmode='group', labels={'value': 'Percentage %'})
    st.plotly_chart(fig1, use_container_width=True)

with col2:
    # Tenure Distribution
    st.subheader("Tenure Distribution by Churn")
    tenure_chart = px.histogram(df, x='tenure', color='Churn',
                               nbins=20, marginal="box")
    st.plotly_chart(tenure_chart, use_container_width=True)

# Machine Learning Prediction Section
st.header("🤖 Churn Prediction")
st.write("Enter customer details to predict churn probability:")

# Create input form
with st.form("prediction_form"):
    col1, col2 = st.columns(2)
    
    with col1:
        tenure = st.slider("Tenure (months)", 0, 72, 12)
        contract = st.selectbox("Contract Type", ["Month-to-month", "One year", "Two year"])
        monthly_charges = st.number_input("Monthly Charges ($)", 20.0, 120.0, 70.0)
    
    with col2:
        internet_service = st.selectbox("Internet Service", ["DSL", "Fiber optic", "No"])
        paperless_billing = st.selectbox("Paperless Billing", ["Yes", "No"])
        payment_method = st.selectbox("Payment Method", 
                                     ["Electronic check", "Mailed check", "Bank transfer", "Credit card"])
    
    submitted = st.form_submit_button("Predict Churn Probability")
    
    if submitted:
        # Simulate prediction (in real project, you'd load a trained model)
        import numpy as np
        # Mock prediction logic
        risk_score = 0.3
        if contract == "Month-to-month": risk_score += 0.4
        if internet_service == "Fiber optic": risk_score += 0.2
        if payment_method == "Electronic check": risk_score += 0.1
        risk_score = min(risk_score, 0.95)
        
        st.success(f"Predicted Churn Probability: **{risk_score*100:.1f}%**")
        if risk_score > 0.5:
            st.error("🚨 High churn risk - Recommend retention campaign!")
        else:
            st.success("✅ Low churn risk")

# Key Insights
st.header("💡 Key Insights")
st.markdown("""
1. **Month-to-month contracts** have the highest churn rate (≈45%)
2. **Higher monthly charges** correlate with increased churn
3. **Electronic check payers** are more likely to churn
4. **Longer tenure customers** are significantly less likely to churn
""")

# Download option
st.sidebar.header("Export Results")
if st.sidebar.button("Download Analysis Report"):
    # Generate a simple report
    report = df.describe().to_csv()
    st.sidebar.download_button(
        label="Download Report (CSV)",
        data=report,
        file_name="Customer churn.csv",
        mime="text/csv"
    )
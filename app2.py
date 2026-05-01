import streamlit as st
import pandas as pd
import joblib

# ======================
# CONFIG UI
# ======================
st.set_page_config(
    page_title="Customer Churn AI",
    page_icon="📉",
    layout="centered"
)

st.markdown("""
    <h1 style='text-align:center; color:#1f4e79;'>📉 Customer Churn Prediction</h1>
    <p style='text-align:center;'>AI-powered telecom customer retention system</p>
    <hr>
""", unsafe_allow_html=True)

# ======================
# LOAD MODEL
# ======================
model = joblib.load("churn_model.pkl")

# ======================
# INPUT UI (SIDEBAR)
# ======================
st.sidebar.header("Customer Profile")

gender = st.sidebar.selectbox("Gender", ["Male", "Female"])
senior = st.sidebar.selectbox("Senior Citizen", [0, 1])
partner = st.sidebar.selectbox("Partner", ["Yes", "No"])
dependents = st.sidebar.selectbox("Dependents", ["Yes", "No"])

tenure = st.sidebar.slider("Tenure (months)", 0, 72, 12)
phone = st.sidebar.selectbox("Phone Service", ["Yes", "No"])
multiple = st.sidebar.selectbox("Multiple Lines", ["Yes", "No", "No phone service"])
internet = st.sidebar.selectbox("Internet Service", ["DSL", "Fiber optic", "No"])

online_security = st.sidebar.selectbox("Online Security", ["Yes", "No", "No internet service"])
contract = st.sidebar.selectbox("Contract", ["Month-to-month", "One year", "Two year"])

monthly = st.sidebar.number_input("Monthly Charges", 0.0)
total = st.sidebar.number_input("Total Charges", 0.0)

# ======================
# INPUT DATAFRAME
# ======================
input_df = pd.DataFrame([[
    gender,
    senior,
    partner,
    dependents,
    tenure,
    phone,
    multiple,
    internet,
    online_security,
    "No",   # OnlineBackup
    "No",   # DeviceProtection
    "No",   # TechSupport
    "No",   # StreamingTV
    "No",   # StreamingMovies
    contract,
    "Yes",  # PaperlessBilling
    "Electronic check",  # PaymentMethod
    monthly,
    total
]], columns=[
    "gender",
    "SeniorCitizen",
    "Partner",
    "Dependents",
    "tenure",
    "PhoneService",
    "MultipleLines",
    "InternetService",
    "OnlineSecurity",
    "OnlineBackup",
    "DeviceProtection",
    "TechSupport",
    "StreamingTV",
    "StreamingMovies",
    "Contract",
    "PaperlessBilling",
    "PaymentMethod",
    "MonthlyCharges",
    "TotalCharges"
])
# ======================
# PREDICTION
# ======================
st.markdown("## 🔍 Prediction Result")

if st.button("Predict Churn 🚀"):
    prediction = model.predict(input_df)
    proba = model.predict_proba(input_df)[0][1]

    st.markdown("---")

    if prediction[0] == 1:
        st.error("⚠️ Customer WILL CHURN")
        st.markdown(f"**Churn Probability:** {proba:.2f}")
    else:
        st.success("✅ Customer will stay")
        st.markdown(f"**Churn Probability:** {proba:.2f}")

# ======================
# FOOTER
# ======================
st.markdown("---")
st.markdown(
    "<p style='text-align:center;'>Made by Chaimaa | ML Project - Customer Churn</p>",
    unsafe_allow_html=True
)
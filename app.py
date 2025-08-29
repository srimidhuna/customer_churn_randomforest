import streamlit as st
import pandas as pd
import pickle
model = pickle.load(open("scaler.pkl", "rb"))
st.title("Customer Churn Prediction")
st.write("Enter customer details:")
monthly_charges = st.number_input("Monthly Charges ($):", min_value=0.0, step=1.0)
tenure = st.number_input("Tenure (months):", min_value=0, step=1)
TechSupport_Yes = st.number_input("Number of Support Calls:", min_value=0,max_value=1)
contract = st.selectbox("Contract Type:", ["Month-to-month", "One year", "Two year"])
if st.button("Predict Churn"):
    contract_one_year = 1 if contract == "One year" else 0
    contract_two_year = 1 if contract == "Two year" else 0
    input_df = pd.DataFrame([{
        "MonthlyCharges": monthly_charges,
        "tenure": tenure,
        "SupportCalls": TechSupport_Yes,
        "Contract_One year": contract_one_year,
        "Contract_Two year": contract_two_year
    }])
    prediction = model.predict(input_df)[0]
    prob = model.predict_proba(input_df)[0][1]
    if prediction == 1:
        st.error(f"Customer is likely to Churn (Probability: {prob:.2f})")
    else:
        st.success(f" Customer is likely to Stay (Probability: {prob:.2f})")
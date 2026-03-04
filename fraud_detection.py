import streamlit as st
import pandas as pd
import joblib

model = joblib.load("fraud_detection_pipeline.pkl")

st.title("Fraud Detection Prediction App")
st.markdown("Please enter the transaction details and use the predict button")
st.divider()

step             = st.number_input("Step (Time Unit)",       min_value=1,   value=1,      step=1)
transaction_type = st.selectbox("Transaction Type",          ["PAYMENT", "TRANSFER", "CASH_OUT"])
amount           = st.number_input("Amount",                 min_value=0.0, value=1000.0)
oldbalanceOrg    = st.number_input("Old Balance (Sender)",   min_value=0.0, value=1000.0)
newbalanceOrig   = st.number_input("New Balance (Sender)",   min_value=0.0, value=0.0)
oldbalanceDest   = st.number_input("Old Balance (Receiver)", min_value=0.0, value=0.0)
newbalanceDest   = st.number_input("New Balance (Receiver)", min_value=0.0, value=0.0)

if st.button("Predict"):
    balancedDiffOrig = oldbalanceOrg  - newbalanceOrig
    balanceDiffDest  = newbalanceDest - oldbalanceDest
    input_data = pd.DataFrame([{
        "step"            : step,
        "type"            : transaction_type,
        "amount"          : amount,
        "oldbalanceOrg"   : oldbalanceOrg,
        "newbalanceOrig"  : newbalanceOrig,
        "oldbalanceDest"  : oldbalanceDest,
        "newbalanceDest"  : newbalanceDest,
        "balancedDiffOrig": balancedDiffOrig,
        "balanceDiffDest" : balanceDiffDest,
    }])
    prediction = model.predict(input_data)[0]
    st.subheader(f"Prediction: {int(prediction)}")
    if prediction == 1:
        st.error("This transaction may be fraudulent!")
    else:
        st.success("This transaction looks legitimate.")

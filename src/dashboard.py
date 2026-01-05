import streamlit as st
import requests
import pandas as pd

# Page config
st.set_page_config(
    page_title="Customer Churn Predictor",
    page_icon="🔮",
    layout="centered"
)

# Header
st.title("🔮 Customer Churn Prediction")
st.markdown("Adjust the customer details below to see the probability of them leaving the bank.")

# Input Form
with st.form("churn_form"):
    col1, col2 = st.columns(2)
    
    with col1:
        credit_score = st.slider("Credit Score", 300, 850, 650)
        age = st.slider("Age", 18, 92, 35)
        tenure = st.slider("Tenure (Years)", 0, 10, 5)
        balance = st.number_input("Account Balance", 0.0, 250000.0, 50000.0)
        estimated_salary = st.number_input("Estimated Salary", 0.0, 200000.0, 40000.0)

    with col2:
        geography = st.selectbox("Geography", ["France", "Spain", "Germany"])
        gender = st.selectbox("Gender", ["Male", "Female"])
        num_of_products = st.slider("Number of Products", 1, 4, 1)
        has_cr_card = st.checkbox("Has Credit Card?", value=True)
        is_active_member = st.checkbox("Is Active Member?", value=True)

    submitted = st.form_submit_button("Predict Churn Risk")

if submitted:
    # Prepare payload for API
    payload = {
        "credit_score": credit_score,
        "geography": geography,
        "gender": gender,
        "age": age,
        "tenure": tenure,
        "balance": balance,
        "num_of_products": num_of_products,
        "has_cr_card": int(has_cr_card),
        "is_active_member": int(is_active_member),
        "estimated_salary": estimated_salary
    }

    try:
        # Call the API
        response = requests.post("http://127.0.0.1:8000/predict", json=payload)
        
        if response.status_code == 200:
            result = response.json()
            prob = result["churn_probability"]
            will_churn = result["will_churn"]
            
            # Display Result
            st.divider()
            if will_churn:
                st.error(f"⚠️ High Risk! Churn Probability: {prob:.1%}")
                st.write("This customer is likely to leave.")
            else:
                st.success(f"✅ Low Risk. Churn Probability: {prob:.1%}")
                st.write("This customer is likely to stay.")
                
            # Visual Bar
            st.progress(prob, text="Risk Level")
            
        else:
            st.error("Error: Could not get prediction from API. Is the server running?")
            
    except requests.exceptions.ConnectionError:
        st.error("❌ Connection Error. Please make sure the API server is running on port 8000.")

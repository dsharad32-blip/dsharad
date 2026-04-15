import streamlit as st
import pandas as pd
import pickle

# Load trained model
model = pickle.load(open("model.pkl", "rb"))

st.title("Customer Churn Prediction App")

st.write("Enter customer details to predict churn probability.")

# -------- Input Fields --------

credit_score = st.number_input("Credit Score", min_value=300, max_value=900)

age = st.number_input("Age", min_value=18, max_value=100)

tenure = st.number_input("Tenure (years with bank)", min_value=0, max_value=10)

balance = st.number_input("Account Balance")

num_products = st.number_input("Number of Products", min_value=1, max_value=4)

has_cr_card = st.selectbox("Has Credit Card", [0,1])

is_active_member = st.selectbox("Is Active Member", [0,1])

estimated_salary = st.number_input("Estimated Salary")

# -------- Prediction --------

if st.button("Predict Churn"):

    input_data = pd.DataFrame({
        'CreditScore':[credit_score],
        'Age':[age],
        'Tenure':[tenure],
        'Balance':[balance],
        'NumOfProducts':[num_products],
        'HasCrCard':[has_cr_card],
        'IsActiveMember':[is_active_member],
        'EstimatedSalary':[estimated_salary]
    })

    prediction = model.predict(input_data)[0]
    probability = model.predict_proba(input_data)[0][1]

    st.subheader("Prediction Result")

    if prediction == 1:
        st.error("Customer is likely to churn")
    else:
        st.success("Customer is likely to stay")

    st.write("Churn Probability:", round(probability*100,2), "%")

# -------- Reason Section --------

    st.subheader("Possible Reasons Behind Churn")

    reasons = []

    if age > 50:
        reasons.append("Older customers tend to switch financial services.")

    if balance > 100000:
        reasons.append("High balance customers may receive better offers from competitors.")

    if num_products == 1:
        reasons.append("Customers with only one product have lower engagement.")

    if is_active_member == 0:
        reasons.append("Inactive customers are more likely to churn.")

    if tenure < 2:
        reasons.append("New customers often leave early if unsatisfied.")

    if len(reasons) == 0:
        st.write("No strong churn indicators detected.")

    else:
        for r in reasons:
            st.write("- ", r)
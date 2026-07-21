import streamlit as st
import pandas as pd
import joblib

from src.recommendation import show_recommendation

from src.prediction import predict_customer
from src.ui import show_sidebar, show_header

# Page Configuration
st.set_page_config(
    page_title="Customer Churn Prediction",
    page_icon="📊",
    layout="centered"
)

# Load Model
model = joblib.load("model/churn_prediction_model.pkl")

# ---------------- CUSTOM CSS ---------------- #

st.markdown("""
<style>

.main{
    background-color:#0E1117;
}

h1{
    color:#4CAF50;
    text-align:center;
}

h3{
    text-align:center;
    color:#B0BEC5;
}

</style>
""", unsafe_allow_html=True)

show_sidebar()
show_header()

st.markdown("## 📝 Customer Information")


# Customer Details
with st.container(border=True):

    col1, col2 = st.columns(2)

    with col1:

        age = st.number_input(
            "Age",
            min_value=18,
            max_value=100,
            value=30
        )

        tenure = st.number_input(
            "Tenure (Months)",
            min_value=1,
            value=12
        )

        satisfaction = st.number_input(
            "Satisfaction Score (1-5)",
            min_value=1,
            max_value=5,
            value=3
        )

        gender = st.selectbox(
            "Gender",
            ["Male", "Female"]
        )

        payment = st.selectbox(
            "Payment Method",
            ["Credit Card", "Debit Card", "Net Banking", "UPI"]
        )

    with col2:

        monthly_charges = st.number_input(
            "Monthly Charges",
            min_value=0,
            value=1000
        )

        support_tickets = st.number_input(
            "Support Tickets",
            min_value=0,
            value=2
        )

        usage = st.number_input(
            "Usage Hours Per Week",
            min_value=0,
            value=20
        )

        subscription = st.selectbox(
            "Subscription Type",
            ["Basic", "Standard", "Premium"]
        )
    
if st.button("🔍 Predict Churn", use_container_width=True):

    customer = pd.DataFrame({
        "CustomerID": [4001],
        "Age": [age],
        "MonthlyCharges": [monthly_charges],
        "TenureMonths": [tenure],
        "SupportTickets": [support_tickets],
        "SatisfactionScore": [satisfaction],
        "UsageHoursPerWeek": [usage],

        "Gender_Male": [1 if gender == "Male" else 0],

        "SubscriptionType_Premium": [1 if subscription == "Premium" else 0],
        "SubscriptionType_Standard": [1 if subscription == "Standard" else 0],

        "PaymentMethod_Debit Card": [1 if payment == "Debit Card" else 0],
        "PaymentMethod_Net Banking": [1 if payment == "Net Banking" else 0],
        "PaymentMethod_UPI": [1 if payment == "UPI" else 0]
    })

    # Prediction
    prediction, churn_probability = predict_customer(model, customer)

    # Risk Level
    if churn_probability < 30:
        risk = "🟢 Low Risk"
    elif churn_probability < 70:
        risk = "🟡 Medium Risk"
    else:
        risk = "🔴 High Risk"

    # Result
    col1, col2 = st.columns(2)

    if prediction[0] == 1:
        st.error("⚠️ Customer Will Churn")
        confidence = churn_probability
    else:
        st.success("✅ Customer Will Not Churn")
        confidence = 100 - churn_probability

    with col1:
        st.metric(
            label="🎯 Confidence",
            value=f"{confidence:.2f}%"
        )

    with col2:
        st.metric(
           label="⚠️ Risk" ,
            value=risk
        )

    # Progress Bar
    st.progress(confidence / 100)
    st.write(f"**Model Confidence:** {confidence:.2f}%")

    # Recommendations
    show_recommendation(risk)

    st.divider()
    st.markdown('<div class="result-box">',unsafe_allow_html=True)

    # yaha prediction wala code rahega

    st.markdown("</div>",unsafe_allow_html=True)

    # Customer Details
    with st.expander("📋 View Customer Details"):

      details = pd.DataFrame({
        "Customer Detail": [
            "Age",
            "Monthly Charges",
            "Tenure",
            "Support Tickets",
            "Satisfaction Score",
            "Usage Hours / Week",
            "Gender",
            "Subscription",
            "Payment Method"
        ],
        "Value": [
            age,
            f"₹{monthly_charges}",
            f"{tenure} Months",
            support_tickets,
            satisfaction,
            usage,
            gender,
            subscription,
            payment
        ]
    })

    st.dataframe(details, use_container_width=True, hide_index=True)
       # ---------------- DOWNLOAD REPORT ---------------- #

    report = pd.DataFrame({

        "Age": [age],

        "Monthly Charges": [monthly_charges],

        "Tenure (Months)": [tenure],

        "Support Tickets": [support_tickets],

        "Satisfaction Score": [satisfaction],

        "Usage Hours / Week": [usage],

        "Gender": [gender],

        "Subscription": [subscription],

        "Payment Method": [payment],

        "Prediction": [
            "Customer Will Churn"
            if prediction[0] == 1
            else "Customer Will Not Churn"
        ],

        "Confidence": [f"{confidence:.2f}%"],

        "Risk Level": [risk]

    })

    st.download_button(

        label="📄 Download Prediction Report",

        data=report.to_csv(index=False),

        file_name="customer_churn_prediction_report.csv",

        mime="text/csv",

        use_container_width=True

    )

# ---------------- FOOTER ---------------- #

st.markdown("---")

st.markdown(
    """
<div style='text-align:center;color:gray;'>

<h4>📊 Customer Churn Prediction Dashboard</h4>

<p>
Built with ❤️ using <b>Python</b>,
<b>Streamlit</b>,
<b>Pandas</b>,
<b>Scikit-Learn</b>
</p>

<p>
Developed by <b>Sachin Kumar Gupta</b>
</p>

<p>
Version 1.0 • 2026
</p>

</div>
""",
unsafe_allow_html=True
)
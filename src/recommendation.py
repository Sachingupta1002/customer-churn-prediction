import streamlit as st


def show_recommendation(risk):

    st.subheader("💡 Recommendations")

    if risk == "🟢 Low Risk":

        st.success("""
✅ Maintain customer satisfaction

✅ Offer loyalty rewards

✅ Keep regular engagement
""")

    elif risk == "🟡 Medium Risk":

        st.warning("""
⚠️ Contact the customer

⚠️ Offer discounts or special plans

⚠️ Resolve support issues quickly
""")

    else:

        st.error("""
🚨 Immediate retention call

🚨 Assign dedicated support executive

🚨 Provide premium offers
""")
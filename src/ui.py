import streamlit as st


def show_sidebar():

    st.sidebar.markdown("# 🤖 Customer Churn AI")

    st.sidebar.divider()

    st.sidebar.success("🟢 Model Loaded Successfully")

    st.sidebar.divider()

    st.sidebar.markdown("### 📊 Project")
    st.sidebar.write("Customer Churn Prediction")

    st.sidebar.markdown("### 🧠 Algorithm")
    st.sidebar.write("Random Forest Classifier")

    st.sidebar.markdown("### 👨‍💻 Developer")
    st.sidebar.write("Sachin Kumar Gupta")

    st.sidebar.markdown("### 📦 Version")
    st.sidebar.write("1.0")

    st.sidebar.divider()

    st.sidebar.markdown("### 💻 Tech Stack")
    st.sidebar.markdown("""
- Python
- Streamlit
- Scikit-Learn
- Pandas
""")

def show_header():

    st.markdown("""
# 📊 Customer Churn Prediction Dashboard

### AI-Powered Customer Retention Prediction using Machine Learning

---
""")
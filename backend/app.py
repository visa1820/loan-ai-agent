import streamlit as st
import requests
import json

st.set_page_config(page_title="AI Loan Agent", layout="centered")

# -----------------------------
# TITLE
# -----------------------------
st.title("🏦 AI Loan Processing Agent")
st.markdown("### 🚀 One-Click AI Loan Approval System")

st.divider()

# -----------------------------
# INPUT FORM
# -----------------------------
st.subheader("📋 Customer Details")

col1, col2 = st.columns(2)

with col1:
    name = st.text_input("Name")
    age = st.number_input("Age", min_value=18, max_value=100, value=25)
    income = st.number_input("Monthly Income", min_value=0, value=30000)

with col2:
    employment_type = st.selectbox(
        "Employment Type",
        ["Salaried", "Self-Employed", "Student"]
    )

    loan_type = st.selectbox(
        "Loan Type",
        ["Personal", "Home", "Car"]
    )

st.subheader("💰 Loan Details")

col3, col4 = st.columns(2)

with col3:
    amount = st.number_input("Loan Amount", min_value=0, value=200000)

with col4:
    tenure = st.number_input("Tenure (months)", min_value=1, value=24)

preferred_interest = st.number_input(
    "Preferred Interest Rate (%)",
    min_value=0.0,
    value=10.0
)

st.divider()

# -----------------------------
# ONE CLICK BUTTON
# -----------------------------
if st.button("🚀 Apply Loan (One-Click AI Agent)", use_container_width=True):

    payload = {
        "name": name,
        "age": age,
        "income": income,
        "employment_type": employment_type,
        "loan_type": loan_type,
        "amount": amount,
        "tenure": tenure,
        "preferred_interest": preferred_interest
    }

    # Basic validation
    if not name:
        st.warning("⚠️ Please enter your name")
        st.stop()

    with st.spinner("🤖 AI is analyzing your loan application..."):

        try:
            response = requests.post(
                "http://127.0.0.1:8000/apply-loan",
                json=payload
            )

            result = response.json()

            st.success("✅ Loan Process Completed")

            st.divider()

            # -----------------------------
            # STATUS
            # -----------------------------
            st.subheader("📊 Eligibility Status")

            col5, col6 = st.columns(2)

            with col5:
                st.metric("Eligible", "Yes" if result["eligible"] else "No")

            with col6:
                st.metric(
                    "Documents Verified",
                    "Yes" if result["documents_verified"] else "No"
                )

            st.divider()

            # -----------------------------
            # AI DECISION (PARSED JSON)
            # -----------------------------
            st.subheader("🤖 AI Loan Decision")

            try:
                decision_data = json.loads(result["decision"])

                col7, col8 = st.columns(2)

                with col7:
                    st.metric("Status", decision_data.get("status", "N/A"))
                    st.metric("Interest Rate", decision_data.get("interest_rate", "N/A"))

                with col8:
                    st.metric("EMI", decision_data.get("emi", "N/A"))

                st.write("### 📝 Reason")
                st.info(decision_data.get("reason", "No reason provided"))

            except:
                # fallback if parsing fails
                st.write(result["decision"])

            st.divider()

            # -----------------------------
            # SUGGESTION
            # -----------------------------
            st.subheader("💡 AI Suggestion")
            st.warning(result["suggestion"])

            st.divider()

            # -----------------------------
            # DISBURSEMENT
            # -----------------------------
            st.subheader("💰 Disbursement Details")
            st.json(result["disbursement"])

        except Exception as e:
            st.error(f"❌ Error: {e}")
import streamlit as st
import requests
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="AI Fraud Detection", layout="wide")

st.title("💳 AI Fraud Detection Dashboard")

st.markdown("---")

# ---------------- INPUT SECTION ----------------

st.subheader("🔍 New Transaction")

customer_name = st.text_input("Customer Name")
amount = st.number_input("Enter Transaction Amount", min_value=0.0)

if st.button("Check Fraud"):

    if customer_name == "":
        st.warning("Please enter customer name")
    else:
        try:
            response = requests.post(
                "http://127.0.0.1:8000/predict",
                json={
                    "customer_name": customer_name,
                    "amount": amount
                }
            )

            if response.status_code == 200:
                result = response.json()

                st.success("Transaction Processed Successfully ✅")

                col1, col2 = st.columns(2)

                with col1:
                    st.write("👤 Customer:", result["customer_name"])
                    st.write("💰 Amount:", result["amount"])
                    st.write("📊 Risk Score:", result["risk_score"])

                with col2:
                    st.write("⚠ Fraud Probability:", result["fraud_probability"])
                    st.write("🚨 Risk Level:", result["risk_level"])
                    st.write("🕒 Time:", result["time"])

            else:
                st.error("Server error: " + response.text)

        except Exception as e:
            st.error("❌ Backend not running! Start FastAPI first.")
            st.write(str(e))

st.markdown("---")

# ---------------- HISTORY SECTION ----------------

st.subheader("📊 Transaction History")

try:
    history_response = requests.get("http://127.0.0.1:8000/transactions")

    if history_response.status_code == 200:

        history = history_response.json()

        if len(history) > 0:

            df = pd.DataFrame(history)
            st.dataframe(df, use_container_width=True)

            fraud_count = df["fraud"].sum()
            genuine_count = len(df) - fraud_count

            st.markdown("### 📈 Summary")

            col1, col2 = st.columns(2)

            with col1:
                st.success(f"Fraud Transactions: {fraud_count}")

            with col2:
                st.info(f"Genuine Transactions: {genuine_count}")

            # ---------------- PIE CHART ----------------
            st.markdown("### 🥧 Fraud vs Genuine Distribution")

            plt.figure()

            labels = ["Fraud", "Genuine"]
            sizes = [fraud_count, genuine_count]

            plt.pie(
                sizes,
                labels=labels,
                autopct="%1.1f%%"
            )

            plt.title("Fraud vs Genuine Transactions")
            st.pyplot(plt)

        else:
            st.info("No transactions yet.")

    else:
        st.error("Failed to fetch transaction history.")

except:
    st.warning("⚠ Backend not running. Start FastAPI first.")

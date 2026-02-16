import streamlit as st
import pickle
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# -------------------------------
# Page Config
# -------------------------------

st.set_page_config(page_title="Trader Profitability Predictor", layout="wide")

st.title("📊 Trader Behavior & Sentiment ML Dashboard")
st.write("Predict next-day profitability bucket using sentiment and behavior features.")

# -------------------------------
# Load Model
# -------------------------------

with open("profit_prediction_model.pkl", "rb") as f:
    model = pickle.load(f)

# -------------------------------
# Sidebar Inputs
# -------------------------------

st.sidebar.header("Input Features")

win_rate = st.sidebar.slider("Win Rate", 0.0, 1.0, 0.5)
avg_size = st.sidebar.number_input("Average Trade Size (USD)", value=5000.0)
long_ratio = st.sidebar.slider("Long Ratio", 0.0, 1.0, 0.5)
sentiment_value = st.sidebar.slider("Fear & Greed Index", 0, 100, 50)

input_data = np.array([[win_rate, avg_size, long_ratio, sentiment_value]])

# -------------------------------
# Prediction Section
# -------------------------------

st.subheader("🔮 Prediction")

if st.button("Predict Next-Day Profitability"):

    prediction = model.predict(input_data)
    probabilities = model.predict_proba(input_data)

    st.success(f"Predicted Profitability Bucket: **{prediction[0]}**")

    # Probability Table
    prob_df = pd.DataFrame(
        probabilities,
        columns=model.classes_
    )

    st.subheader("📈 Prediction Probabilities")
    st.dataframe(prob_df)

# -------------------------------
# Feature Importance
# -------------------------------

st.subheader("📊 Feature Importance")

if hasattr(model, "feature_importances_"):

    feature_names = ["Win Rate", "Avg Size", "Long Ratio", "Sentiment Value"]
    importance = pd.Series(model.feature_importances_, index=feature_names)

    fig, ax = plt.subplots()
    importance.sort_values().plot(kind="barh", ax=ax)
    ax.set_title("Model Feature Importance")

    st.pyplot(fig)

# -------------------------------
# Input Visualization
# -------------------------------

st.subheader("📉 Input Feature Overview")

input_df = pd.DataFrame({
    "Feature": ["Win Rate", "Avg Size", "Long Ratio", "Sentiment"],
    "Value": [win_rate, avg_size, long_ratio, sentiment_value]
})

fig2, ax2 = plt.subplots()
ax2.bar(input_df["Feature"], input_df["Value"])
ax2.set_title("Current Input Values")

st.pyplot(fig2)

st.markdown("---")
st.caption("Built with Streamlit • Machine Learning Model: Random Forest")

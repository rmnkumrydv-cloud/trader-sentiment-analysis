

📊 Trader Behavior & Sentiment-Based Profitability Analysis
📌 Live Application

🚀 Streamlit App:
👉 https://trader-profit-predictor.streamlit.app/

📌 Project Overview

This project analyzes how trader performance and behavior change across different market sentiment regimes using historical trade data and the Fear & Greed Index.

The goal is to understand:

How profitability varies across sentiment conditions

Whether trader behavior changes during Fear vs Greed regimes

How trader segmentation impacts performance

Whether sentiment + behavioral features can predict next-day profitability

How insights can be translated into actionable trading strategies

This project includes Exploratory Data Analysis (EDA), behavioral segmentation, predictive modeling, and an interactive Streamlit dashboard.

🎯 Objectives

Analyze performance metrics across sentiment regimes

Identify behavioral shifts in trading activity

Segment traders into behavioral archetypes

Build a machine learning model to predict next-day profitability

Provide actionable strategy recommendations

📂 Project Structure
trader-sentiment-analysis/
│
├── app.py                      # Streamlit dashboard
├── Clean_eda.ipynb             # Data cleaning & exploratory analysis
├── model.ipynb                 # Machine learning model training
├── use_experiment.ipynb        # Additional experiments
├── historical_data.csv         # Trading dataset
├── fear_greed_index.csv        # Sentiment dataset
├── profit_prediction_model.pkl # Trained ML model
├── requirements.txt            # Project dependencies
├── Presentation.pptx.pdf       # Final presentation
└── Data Science Intern project.docx

📊 Key Insights
1️⃣ Profitability Peaks During Fear Regimes

Average daily PnL is highest during Fear and Extreme Fear conditions.
Volatility-driven environments create larger profit opportunities.

2️⃣ Win Rate Is Highest During Extreme Greed

Although win rate peaks during Extreme Greed, total profitability is lower compared to Fear regimes.
This suggests smaller but more consistent wins in Greed markets.

3️⃣ Infrequent Traders Outperform Frequent Traders

Infrequent traders generate more than 2x higher average PnL compared to frequent traders.
Selective trading outperforms overtrading.

4️⃣ Larger Position Sizes Correlate With Higher Profitability

Large position traders earn nearly 4x higher average PnL than small position traders.
Capital commitment strongly correlates with returns.

5️⃣ Behavioral Shifts Occur Across Sentiment Regimes

Directional bias and trade frequency change based on market sentiment.

🤖 Machine Learning Model

Model: Random Forest Classifier

Target:

Low

Medium

High next-day profitability

Features:

Win rate

Average trade size

Long ratio

Sentiment value

The trained model is stored as:

profit_prediction_model.pkl


The deployed Streamlit app allows users to input behavioral and sentiment parameters to predict next-day profitability bucket.

🚀 Running the Project Locally
1️⃣ Clone the repository
git clone https://github.com/yourusername/trader-sentiment-analysis.git
cd trader-sentiment-analysis

2️⃣ Install dependencies
pip install -r requirements.txt

3️⃣ Run the Streamlit dashboard
streamlit run app.py

🛠 Technologies Used

Python

Pandas

NumPy

Matplotlib

Scikit-learn

Streamlit

📈 Actionable Strategy Recommendations

Increase capital allocation selectively during Fear regimes.

Reduce exposure and avoid overtrading during Greed regimes.

Apply segment-specific trading discipline.

📌 Conclusion

This project demonstrates that:

Market sentiment significantly impacts trading performance.

Behavioral patterns vary across regimes.

Position sizing and trade frequency strongly influence profitability.

Sentiment + behavioral features provide predictive signal.

Data-driven rules can be translated into actionable trading strategies.

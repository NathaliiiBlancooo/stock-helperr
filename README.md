# Stock Helper App

A simple Streamlit app that lets you enter an investment amount and a stock ticker,
then shows you technical indicators (SMA, RSI) and basic buy/sell suggestions.

## How to Run Locally

1. Install Python 3.9+ from [python.org](https://www.python.org/downloads/)
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the app:
   ```bash
   streamlit run stock_helper_app.py
   ```

## How to Deploy on Streamlit Cloud

1. Upload all files in this folder to a public GitHub repository.
2. Go to [share.streamlit.io](https://share.streamlit.io/), connect your GitHub, and create a new app.
3. Set the main file path to `stock_helper_app.py` and deploy.
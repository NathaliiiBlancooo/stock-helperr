
import streamlit as st
import yfinance as yf
import pandas as pd
import datetime

st.set_page_config(page_title="Stock Helper App", layout="wide")

st.title("📈 Stock Helper App")
st.write("Enter an amount, pick a stock, and get buy/sell guidance based on technical indicators.")

# User inputs
ticker = st.text_input("Enter Stock Ticker (e.g., AAPL, TSLA):", "AAPL").upper()
amount = st.number_input("Amount to invest ($):", min_value=1.0, step=1.0)

if st.button("Analyze"):
    end = datetime.date.today()
    start = end - datetime.timedelta(days=90)

    data = yf.download(ticker, start=start, end=end)
    
    if data.empty:
        st.error("No data found for this ticker. Try another one.")
    else:
        # Calculate technical indicators
        data['SMA20'] = data['Close'].rolling(window=20).mean()
        data['SMA50'] = data['Close'].rolling(window=50).mean()
        delta = data['Close'].diff()
        gain = (delta.where(delta > 0, 0)).rolling(window=14).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(window=14).mean()
        rs = gain / loss
        data['RSI'] = 100 - (100 / (1 + rs))

        latest_price = data['Close'][-1]
        shares = amount / latest_price

        st.subheader(f"Analysis for {ticker}")
        st.write(f"**Latest Price:** ${latest_price:.2f}")
        st.write(f"**Shares you can buy:** {shares:.4f}")

        # Simple buy/sell signals
        latest_rsi = data['RSI'][-1]
        if latest_rsi < 30:
            st.success("RSI suggests this stock is **oversold**. Possible BUY signal.")
        elif latest_rsi > 70:
            st.warning("RSI suggests this stock is **overbought**. Possible SELL signal.")
        else:
            st.info("RSI suggests the stock is neutral.")

        st.line_chart(data[['Close', 'SMA20', 'SMA50']])

        st.subheader("Data Table")
        st.dataframe(data.tail(10))

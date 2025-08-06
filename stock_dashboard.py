import streamlit as st
import yfinance as yf
import pandas as pd
import plotly.graph_objs as go

# App title
st.title("📈 Real-Time Stock Market Dashboard")

# Sidebar for user input
ticker = st.sidebar.text_input("Enter Stock Ticker", value="AAPL").upper()
start_date = st.sidebar.date_input("Start Date", pd.to_datetime("2023-01-01"))
end_date = st.sidebar.date_input("End Date", pd.to_datetime("today"))

# Download stock data
@st.cache_data(ttl=300)  # Cache for 5 minutes
def load_data(ticker, start, end):
    return yf.download(ticker, start=start, end=end)

# Load data
data = load_data(ticker, start_date, end_date)

if data.empty:
    st.error("⚠️ No data found. Please check the ticker or date range.")
else:
    # Show raw data
    st.subheader(f"{ticker} Stock Data")
    st.dataframe(data.tail())

    # Plot closing price
    fig_close = go.Figure()
    fig_close.add_trace(go.Scatter(x=data.index, y=data['Close'], name='Close Price'))
    fig_close.update_layout(title=f"{ticker} Closing Price", xaxis_title="Date", yaxis_title="Price (USD)")
    st.plotly_chart(fig_close, use_container_width=True)

    # Moving Average
    data["MA20"] = data["Close"].rolling(window=20).mean()
    fig_ma = go.Figure()
    fig_ma.add_trace(go.Scatter(x=data.index, y=data['Close'], name='Close'))
    fig_ma.add_trace(go.Scatter(x=data.index, y=data['MA20'], name='20-Day MA'))
    fig_ma.update_layout(title="Moving Average (20 days)", xaxis_title="Date", yaxis_title="Price (USD)")
    st.plotly_chart(fig_ma, use_container_width=True)

    # Volume
    fig_vol = go.Figure()
    fig_vol.add_trace(go.Bar(x=data.index, y=data['Volume'], name='Volume'))
    fig_vol.update_layout(title="Volume Traded", xaxis_title="Date", yaxis_title="Volume")
    st.plotly_chart(fig_vol, use_container_width=True)

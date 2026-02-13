import streamlit as st
from prophet import Prophet
import plotly.express as px

def show(df):

    st.header("🔮 Demand Forecast")

    forecast_df = df.groupby("Date")["Bookings"].sum().reset_index()
    forecast_df.columns=["ds","y"]

    model = Prophet()
    model.fit(forecast_df)

    future = model.make_future_dataframe(30)
    forecast = model.predict(future)

    fig = px.line(forecast, x="ds", y="yhat", template="plotly_dark")
    st.plotly_chart(fig, width="stretch")

import streamlit as st
import plotly.express as px

def show(df):

    st.header("📊 Market Overview")

    trend = df.groupby("Date")["Bookings"].sum().reset_index()

    fig = px.line(trend, x="Date", y="Bookings", template="plotly_dark")
    st.plotly_chart(fig, width="stretch")

    fig2 = px.bar(df, x="Sport", y="Bookings", color="City", template="plotly_dark")
    st.plotly_chart(fig2, width="stretch")

import streamlit as st
from sklearn.linear_model import LinearRegression

def show(df):

    st.header("💰 Pricing Intelligence")

    X = df[["Price"]]
    y = df["Bookings"]

    model = LinearRegression().fit(X,y)

    change = st.slider("Price Change %",-30,50,0)

    new_price = df.Price*(1+change/100)
    predicted = model.predict(new_price.values.reshape(-1,1))

    st.metric("Projected Bookings", int(predicted.sum()))

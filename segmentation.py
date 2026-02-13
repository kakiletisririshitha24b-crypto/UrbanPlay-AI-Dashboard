import streamlit as st
from sklearn.cluster import KMeans
import plotly.express as px

def show(df):

    st.header("👥 Customer Segmentation")

    kmeans = KMeans(3)
    df["Cluster"] = kmeans.fit_predict(df[["Bookings","Price","Utilisation"]])

    fig = px.scatter(
        df,
        x="Price",
        y="Bookings",
        color=df.Cluster.astype(str),
        template="plotly_dark"
    )

    st.plotly_chart(fig,width="stretch")

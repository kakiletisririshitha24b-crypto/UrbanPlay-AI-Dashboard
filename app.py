import streamlit as st
import pandas as pd
import time

import demand_overview
import forecast
import pricing_simulator
import segmentation

st.set_page_config(layout="wide")

# ---------- GLASS UI ----------
st.markdown("""
<style>

.stApp {
    background: linear-gradient(120deg,#0f172a,#020617);
    color:white;
}

section[data-testid="stSidebar"] {
    background: rgba(255,255,255,0.05);
    backdrop-filter: blur(12px);
}

.main-title {
    font-size:42px;
    font-weight:700;
    background: linear-gradient(90deg,#60a5fa,#22d3ee);
    -webkit-background-clip:text;
    -webkit-text-fill-color:transparent;
}

.glass-card {
    background: rgba(255,255,255,0.08);
    backdrop-filter: blur(15px);
    padding:25px;
    border-radius:18px;
    border:1px solid rgba(255,255,255,0.15);
    text-align:center;
}

</style>
""", unsafe_allow_html=True)

# ---------- LOAD DATA ----------
df = pd.read_csv("data/urbanplay_data.csv")
df["Date"] = pd.to_datetime(df["Date"])

# ---------- SESSION FILTERS ----------
for key, default in {
    "city":[],
    "sport":[],
    "slot":[],
    "user":[],
    "price":(300,1200)
}.items():
    if key not in st.session_state:
        st.session_state[key] = default

# ---------- SIDEBAR ----------
st.sidebar.title("🏙 UrbanPlay Dashboard")

page = st.sidebar.radio(
    "Navigation",
    ["Home","Market Overview","Demand Forecast","Pricing Intelligence","Customer Segmentation"]
)

st.sidebar.header("🎛 Filters")

st.session_state.city = st.sidebar.multiselect(
    "City", df.City.unique(), default=st.session_state.city
)

st.session_state.sport = st.sidebar.multiselect(
    "Sport", df.Sport.unique(), default=st.session_state.sport
)

st.session_state.slot = st.sidebar.multiselect(
    "Time Slot", df.Slot.unique(), default=st.session_state.slot
)

st.session_state.user = st.sidebar.multiselect(
    "User Type", df.User_Type.unique(), default=st.session_state.user
)

st.session_state.price = st.sidebar.slider(
    "Price Range",
    int(df.Price.min()),
    int(df.Price.max()),
    value=st.session_state.price
)

# ---------- APPLY FILTER ----------
filtered_df = df.copy()

if st.session_state.city:
    filtered_df = filtered_df[filtered_df.City.isin(st.session_state.city)]

if st.session_state.sport:
    filtered_df = filtered_df[filtered_df.Sport.isin(st.session_state.sport)]

if st.session_state.slot:
    filtered_df = filtered_df[filtered_df.Slot.isin(st.session_state.slot)]

if st.session_state.user:
    filtered_df = filtered_df[filtered_df.User_Type.isin(st.session_state.user)]

filtered_df = filtered_df[
    (filtered_df.Price >= st.session_state.price[0]) &
    (filtered_df.Price <= st.session_state.price[1])
]

# ---------- TITLE ----------
st.markdown('<div class="main-title">UrbanPlay AI Market Intelligence</div>', unsafe_allow_html=True)
st.divider()

# ---------- ANIMATED COUNTER FUNCTION ----------
def animated_metric(title, value):

    placeholder = st.empty()

    for i in range(0, value+1, max(1,value//40)):
        placeholder.markdown(
            f'<div class="glass-card"><h3>{title}</h3><h1>{i}</h1></div>',
            unsafe_allow_html=True
        )
        time.sleep(0.01)

    placeholder.markdown(
        f'<div class="glass-card"><h3>{title}</h3><h1>{value}</h1></div>',
        unsafe_allow_html=True
    )

# ---------- HOME PAGE ----------
if page == "Home":

    if filtered_df.empty:
        st.warning("No data available")
    else:

        col1,col2,col3 = st.columns(3)

        with col1:
            animated_metric("Total Bookings", int(filtered_df.Bookings.sum()))

        with col2:
            animated_metric("Utilisation", int(filtered_df.Utilisation.mean()))

        with col3:
            animated_metric("Average Price", int(filtered_df.Price.mean()))

        st.success(
            f"Top sport: {filtered_df.groupby('Sport')['Bookings'].sum().idxmax()} | "
            f"Top city: {filtered_df.groupby('City')['Bookings'].sum().idxmax()}"
        )

# ---------- PAGE ROUTING ----------
elif page == "Market Overview":
    demand_overview.show(filtered_df)

elif page == "Demand Forecast":
    forecast.show(filtered_df)

elif page == "Pricing Intelligence":
    pricing_simulator.show(filtered_df)

elif page == "Customer Segmentation":
    segmentation.show(filtered_df)

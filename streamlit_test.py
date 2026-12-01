
import streamlit as st

st.set_page_config(
    page_title="Smart Agriculture",
    page_icon="🌱",
    layout="wide"
)

st.title("🌱 Smart Crop Watering System")

st.subheader("Welcome to Smart Agriculture Dashboard")

st.write("Monitor weather and manage your farm water usage.")

st.success("Streamlit is working successfully!")

st.metric("Temperature", "32 °C")
st.metric("Humidity", "65%")

crop = st.selectbox(
    "Select Your Crop",
    ["Wheat", "Rice", "Cotton", "Sugarcane", "Maize"]
)

st.write("Selected Crop:", crop)

water = st.slider(
    "Select Water Quantity (Liters)",
    0, 1000, 500
)

st.write("Water Quantity:", water, "Liters")

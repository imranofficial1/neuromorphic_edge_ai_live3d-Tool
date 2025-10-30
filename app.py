# app.py
import streamlit as st
import time

# Import modules
from modules import (
    dashboard_live3d,
    solar_live3d,
    brain_live3d,
    farm_map_3d,
    sensors_3d,
    sustainability_3d
)

# ----------------------------
# App Configuration
# ----------------------------
st.set_page_config(
    page_title="Neuromorphic Edge AI – Smart Farm 3D",
    page_icon="🌾",
    layout="wide"
)

# ----------------------------
# Sidebar
# ----------------------------
try:
    st.sidebar.image("assets/farm_icon.png", width=70)
except Exception:
    st.sidebar.write("🌾")

st.sidebar.title("🌿 Neuromorphic Edge AI")

# Main Navigation
main_section = st.sidebar.radio(
    "Select Mode:",
    [
        "🌍 3D Smart Farm Dashboards",
        "⚡ Live 3D Simulations"
    ]
)

# ----------------------------
# 3D Dashboards (Static / Analytical)
# ----------------------------
if main_section == "🌍 3D Smart Farm Dashboards":
    page = st.sidebar.radio("Navigate to:", [
        "Village Farm Map (3D)",
        "Sensors & Monthly History (3D)",
        "Sustainability & Efficiency 3D"
    ])

    if page == "Village Farm Map (3D)":
        st.header("🏞️ Village Farm Map (3D)")
        farm_map_3d.run()
    elif page == "Sensors & Monthly History (3D)":
        st.header("📈 Sensors & Monthly History (3D)")
        sensors_3d.run()
    elif page == "Sustainability & Efficiency 3D":
        st.header("🌱 Sustainability & Efficiency 3D")
        sustainability_3d.run()

# ----------------------------
# Live 3D Simulations
# ----------------------------
elif main_section == "⚡ Live 3D Simulations":
    page = st.sidebar.radio("Go to:", [
        "Smart Farm Live Dashboard",
        "Solar & Energy Real-Time 3D",
        "Neuromorphic Brain Auto Simulation"
    ])

    if page == "Smart Farm Live Dashboard":
        st.header("🌾 Smart Farm Live 3D Dashboard")
        dashboard_live3d.run()
    elif page == "Solar & Energy Real-Time 3D":
        st.header("☀️ Solar & Energy Real-Time 3D")
        solar_live3d.run()
    elif page == "Neuromorphic Brain Auto Simulation":
        st.header("🧠 Neuromorphic Brain Auto Simulation")
        brain_live3d.run()

# ----------------------------
# Footer
# ----------------------------
st.markdown("---")
st.caption("Developed by Neuromorphic Edge AI – Smart Farm Research 🌾")

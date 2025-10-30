# modules/dashboard_live3d.py
import streamlit as st
import numpy as np
import plotly.graph_objects as go
import time

def run():
    st.title("🌾 Smart Farm Live 3D Dashboard")
    st.markdown("Real-time 3D visualization of farm environmental parameters.")
    st.info("Updating every second — live simulation of Temperature, Humidity, and Soil Moisture.")

    container = st.empty()
    for frame in range(150):
        t = np.linspace(0, 2*np.pi, 20)
        temp = 25 + 5*np.sin(t + frame/10)
        hum = 60 + 10*np.cos(t + frame/12)
        soil = 70 + 15*np.cos(t + frame/8)
        eff = temp * 0.3 + hum * 0.3 + soil * 0.4

        fig = go.Figure(data=[go.Scatter3d(
            x=temp, y=hum, z=soil,
            mode='markers',
            marker=dict(size=8, color=eff, colorscale='Viridis')
        )])
        fig.update_layout(
            scene=dict(
                xaxis_title="Temperature (°C)",
                yaxis_title="Humidity (%)",
                zaxis_title="Soil Moisture (%)"
            ),
            margin=dict(l=0, r=0, b=0, t=30),
            height=600
        )
        container.plotly_chart(fig, use_container_width=True)
        time.sleep(1)

# modules/sensors_3d.py
import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go

def run():
    st.title("📡 Sensors & Monthly History — 3D Time Visualization")
    st.markdown("Simulated sensor grid for Temperature, Soil Moisture and Humidity across 10 nodes and 30 days.")

    nodes = [f"Node-{i+1}" for i in range(10)]
    days = pd.date_range(end=pd.Timestamp.today(), periods=30)
    # Build 3D grid: nodes x days
    temp = np.random.uniform(20, 34, (len(nodes), len(days)))
    soil = np.random.uniform(30, 90, (len(nodes), len(days)))
    hum = np.random.uniform(45, 85, (len(nodes), len(days)))

    st.subheader("Temperature Surface (nodes vs days)")
    fig1 = go.Figure(data=[go.Surface(z=temp, x=list(range(len(days))), y=list(range(len(nodes))))])
    fig1.update_layout(title="Temperature (C) — surface: node vs day", autosize=True, height=500,
                       scene=dict(xaxis_title='Day index', yaxis_title='Node index', zaxis_title='Temp (°C)'))
    st.plotly_chart(fig1, use_container_width=True)

    st.subheader("Select Node to view time-series")
    node_idx = st.slider("Node index", 1, len(nodes), 1) - 1
    df = pd.DataFrame({
        "Day": days,
        "Temperature": temp[node_idx],
        "Soil": soil[node_idx],
        "Humidity": hum[node_idx]
    }).set_index("Day")
    st.line_chart(df)
    st.markdown(f"**Showing Node**: {nodes[node_idx]}. Use this to explore monthly trends for each station.")

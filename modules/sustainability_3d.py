# modules/sustainability_3d.py
import streamlit as st
import plotly.express as px
import pandas as pd
import numpy as np

def run():
    st.title("🌍 Sustainability & Efficiency — 3D Visuals")
    st.markdown("Visualize sustainability metrics and CO₂/energy savings estimates.")

    metrics = pd.DataFrame({
        "Metric": ["Energy Saved", "CO₂ Reduced", "Water Efficiency", "Yield Boost"],
        "Value": [94, 88, 72, 65]
    })
    fig = px.bar(metrics, x="Metric", y="Value", text="Value", color="Metric", height=520,
                 color_discrete_sequence=px.colors.qualitative.Vivid)
    fig.update_layout(margin=dict(l=10, r=10, t=40, b=10))
    st.plotly_chart(fig, use_container_width=True)

    # 3D radial-like visualization: create a 3D scatter with values placed on a circle
    angles = np.linspace(0, 2*np.pi, len(metrics), endpoint=False)
    x = np.cos(angles) * metrics["Value"]
    y = np.sin(angles) * metrics["Value"]
    z = metrics["Value"] * 0.05

    df = pd.DataFrame({"Metric": metrics["Metric"], "x": x, "y": y, "z": z, "Value": metrics["Value"]})
    fig3d = px.scatter_3d(df, x="x", y="y", z="z", size="Value", color="Metric", text="Metric",
                         color_discrete_sequence=px.colors.qualitative.Dark24)
    fig3d.update_layout(height=600, margin=dict(l=0, r=0, t=40, b=0))
    st.plotly_chart(fig3d, use_container_width=True)

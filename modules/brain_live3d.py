# modules/brain_live3d.py
import streamlit as st
import numpy as np
import plotly.graph_objects as go
import time

def run():
    st.title("🧠 Neuromorphic Brain Auto Simulation")
    st.markdown("Continuous spiking neuron activity — no button needed, runs automatically.")
    st.info("Neurons light up dynamically to simulate real-time brain computation.")

    np.random.seed(42)
    N = 120
    theta = np.random.uniform(0, 2*np.pi, N)
    phi = np.arccos(np.random.uniform(-1, 1, N))
    r = np.random.uniform(0.6, 1.0, N)
    x = r * np.sin(phi) * np.cos(theta)
    y = r * np.sin(phi) * np.sin(theta)
    z = r * np.cos(phi)

    chart = st.empty()

    for t in range(200):
        activity = np.random.rand(N)
        fig = go.Figure(data=[go.Scatter3d(
            x=x, y=y, z=z, mode='markers',
            marker=dict(size=5+activity*15, color=activity, colorscale='YlOrRd', opacity=0.9)
        )])
        fig.update_layout(
            scene=dict(
                xaxis=dict(showgrid=False),
                yaxis=dict(showgrid=False),
                zaxis=dict(showgrid=False)
            ),
            margin=dict(l=0, r=0, b=0, t=40),
            height=600
        )
        chart.plotly_chart(fig, use_container_width=True)
        time.sleep(1)

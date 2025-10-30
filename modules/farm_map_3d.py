# modules/farm_map_3d.py
import streamlit as st
import folium
from streamlit_folium import st_folium
import pandas as pd

def run():
    st.title("🏞️ Village Farm Map (3D)")
    st.markdown("Interactive village-level farm map with crop health indicators.")

    villages = [
        {"name": "Karur Village Farm", "lat": 10.9589, "lon": 78.0907, "status":"Healthy"},
        {"name": "Erode Village Farm", "lat": 11.3410, "lon": 77.7172, "status":"Pest Alert"},
        {"name": "Dindigul Village Farm", "lat": 10.3750, "lon": 77.9803, "status":"Low Water"},
        {"name": "Salem Village Farm", "lat": 11.6643, "lon": 78.1460, "status":"Solar Charging"}
    ]
    df = pd.DataFrame(villages)

    m = folium.Map(location=[df.lat.mean(), df.lon.mean()], zoom_start=8, tiles="CartoDB positron")
    icon_url = "assets/farm_icon.png"

    for _, r in df.iterrows():
        popup = folium.Popup(f"<b>{r['name']}</b><br>Status: {r['status']}", max_width=300)
        try:
            icon = folium.CustomIcon(icon_image=icon_url, icon_size=(36,36))
        except:
            icon = None
        folium.Marker(location=[r["lat"], r["lon"]], popup=popup, icon=icon).add_to(m)

    st_folium(m, width=900, height=600)
    st.markdown("**Legend:** 🟢 Healthy • ⚠️ Pest Alert • 💧 Low Water • ☀️ Solar Charging")

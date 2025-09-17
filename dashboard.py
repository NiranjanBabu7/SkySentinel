import streamlit as st
import pandas as pd
import plotly.express as px

st.title("SkySentinel: Airspace Risk Dashboard")

# Load sample telemetry data
df = pd.read_csv("data/sample_telemetry.csv")

# Example: Plot drone locations
fig = px.scatter_mapbox(df, lat="latitude", lon="longitude",
                        color="anomaly_prob", size="anomaly_prob",
                        color_continuous_scale=px.colors.cyclical.IceFire,
                        size_max=15, zoom=5)
fig.update_layout(mapbox_style="open-street-map")
fig.update_layout(margin={"r":0,"t":0,"l":0,"b":0})
st.plotly_chart(fig)

# Show telemetry table
st.subheader("Telemetry Data")
st.dataframe(df)

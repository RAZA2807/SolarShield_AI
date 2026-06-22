import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="SolarShield AI",
    page_icon="☀️",
    layout="wide"
)

st.title("☀️ SolarShield AI")
st.subheader("Aditya-L1 Solar Flare Forecasting System")
st.success("System Ready")

# Load Data
solexs_catalog = pd.read_csv(
    "outputs/solexs_flare_catalog.csv"
)

hel1os_catalog = pd.read_csv(
    "outputs/hel1os_flare_catalog.csv"
)

# Metrics
col1, col2 = st.columns(2)

with col1:
    st.metric(
        "SoLEXS Events",
        len(solexs_catalog)
    )

with col2:
    st.metric(
        "HEL1OS Events",
        len(hel1os_catalog)
    )

# SoLEXS Table
st.header("🌞 SoLEXS Flare Events")
st.dataframe(solexs_catalog)

# HEL1OS Table
st.header("⚡ HEL1OS Hard X-Ray Events")
st.dataframe(hel1os_catalog)

# Peak Count Graph
st.header("📈 SoLEXS Peak Counts")

fig, ax = plt.subplots(figsize=(10,4))

ax.plot(
    solexs_catalog["peak_counts"]
)

ax.set_ylabel("Peak Counts")
ax.set_xlabel("Event Number")

st.pyplot(fig)

# Risk Indicator

st.header("🚨 Solar Flare Risk Level")

max_peak = solexs_catalog["peak_counts"].max()

if max_peak > 12:
    st.error("HIGH RISK")
elif max_peak > 9:
    st.warning("MEDIUM RISK")
else:
    st.success("LOW RISK")

st.write(
    f"Maximum Peak Count: {max_peak:.2f}"
)

lead_report = pd.read_csv(
    "outputs/lead_time_report.csv"
)
st.header("⏳ Early Warning System")

st.metric(
    "Average Lead Time",
    f"{lead_report['value'][0]:.1f} min"
)

st.header("📋 Mission Summary")

st.markdown("""
### SolarShield AI

- Uses Aditya-L1 SoLEXS soft X-ray observations
- Uses HEL1OS hard X-ray observations
- Detects solar flare events
- Forecasts flare activity using LSTM
- Classifies flare risk using Random Forest
- Provides early warning capability
""")


st.header("📈 Model Performance")

col1, col2 = st.columns(2)

with col1:
    st.metric(
        "Random Forest Accuracy",
        "75%"
    )

with col2:
    st.metric(
        "LSTM MSE",
        "0.0129"
    )
    
 

st.header("📊 Dataset Statistics")

c1, c2 = st.columns(2)

with c1:
    st.metric("SoLEXS Samples", "15,789")
    st.metric("SoLEXS Events", "11")

with c2:
    st.metric("HEL1OS Samples", "43,177")
    st.metric("HEL1OS Events", "1")
    
    
    
st.markdown("---")

st.caption(
    "SolarShield AI • Aditya-L1 Solar Flare Forecasting System • Bharatiya Antariksh Hackathon"
)
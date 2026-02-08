import streamlit as st
import requests

st.set_page_config(layout="wide", page_title="🔥 IoT Fire Monitoring Dashboard")

# API endpoints
SENSOR_API = "http://127.0.0.1:8000/sensor-data"
PREDICTION_API = "http://127.0.0.1:8000/fire-prediction"

# Fetch data from backend
sensor_data = requests.get(SENSOR_API).json()
prediction = requests.get(PREDICTION_API).json()

# Layout: two columns
col1, col2 = st.columns([1, 1])

# ------------------- Left Side: Sensors -------------------
with col1:
    st.markdown("## 🛰️ Sensors Monitoring")

    # MQ-2 Gas Sensor
    st.markdown("### MQ-2 Gas Sensor")
    st.metric(label="Gas Level (PPM)", value=f"{sensor_data['mq2_gas']:.2f}")

    # DHT11 Temperature & Humidity
    st.markdown("### 🌡️ Temperature & Humidity")
    st.metric(label="Temperature (°C)", value=f"{sensor_data['temperature']:.1f}")
    st.metric(label="Humidity (%)", value=f"{sensor_data['humidity']:.1f}")

    # IR Sensor
    st.markdown("### 🔥 IR Sensor")
    fire_detected = sensor_data["ir_fire"]
    fire_status = "Detected ⚠️" if fire_detected else "Not Detected ✅"
    st.metric(label="Fire Detected?", value=fire_status)

    # ESP32 Camera
    st.markdown("### 📷 ESP32 Camera")
    st.image(
        sensor_data["camera_frame_url"],
        caption="Live Camera Feed",
        use_column_width=True,
    )

# ------------------- Right Side: Predictions -------------------
with col2:
    st.markdown("## 🔮 Fire Prediction Results")

    # IoT Prediction
    st.markdown("### IoT-based Fire Prediction")
    iot_pred = prediction["iot_fire_prediction"]
    iot_color = (
        "red"
        if iot_pred == "High Risk"
        else "orange" if iot_pred == "Medium Risk" else "green"
    )
    st.markdown(
        f"<div style='background-color:{iot_color};padding:10px;border-radius:5px;color:white;text-align:center;font-weight:bold'>{iot_pred}</div>",
        unsafe_allow_html=True,
    )

    # YOLO Prediction
    st.markdown("### YOLO-based Fire Detection")
    yolo_pred = prediction["yolo_fire_prediction"]
    yolo_color = "red" if yolo_pred == "Fire Detected" else "green"
    st.markdown(
        f"<div style='background-color:{yolo_color};padding:10px;border-radius:5px;color:white;text-align:center;font-weight:bold'>{yolo_pred}</div>",
        unsafe_allow_html=True,
    )

    # Active Fire Status
    st.markdown("### Is Active Fire?")
    active_fire = "🔥 YES" if prediction["is_fire_active"] else "✅ NO"
    st.markdown(
        f"<h3 style='color:{'red' if prediction['is_fire_active'] else 'green'}'>{active_fire}</h3>",
        unsafe_allow_html=True,
    )

    # VLM Text Output
    st.markdown("### 📝 VLM Text Output")
    vlm_output = prediction["vlm_output"]
    st.info(vlm_output)

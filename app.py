import streamlit as st
import requests
import plotly.graph_objects as go

st.set_page_config(
    layout="wide",
    page_title="🔥 IoT Fire Monitoring Dashboard",
    initial_sidebar_state="expanded",
)

# Custom CSS for better styling
st.markdown(
    """
    <style>
    /* Main background and text */
    .main {
        background: linear-gradient(135deg, #1e1e2e 0%, #2d2d44 100%);
    }
    
    /* Navigation bar */
    .nav-bar {
        background: linear-gradient(90deg, #ff6b6b 0%, #ee5a6f 100%);
        padding: 1rem 2rem;
        border-radius: 10px;
        margin-bottom: 2rem;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.3);
    }
    
    .nav-title {
        color: white;
        font-size: 2rem;
        font-weight: bold;
        margin: 0;
        text-align: center;
    }
    
    .nav-subtitle {
        color: rgba(255, 255, 255, 0.9);
        font-size: 1rem;
        text-align: center;
        margin-top: 0.5rem;
    }
    
    /* Metric cards */
    .metric-card {
        background: rgba(255, 255, 255, 0.05);
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 4px solid #ff6b6b;
        margin-bottom: 1rem;
        backdrop-filter: blur(10px);
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.2);
    }
    
    /* Section headers */
    .section-header {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        padding: 0.8rem 1.5rem;
        border-radius: 8px;
        color: white;
        font-weight: bold;
        margin-bottom: 1.5rem;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.2);
    }
    
    /* Prediction cards */
    .prediction-box {
        padding: 1.5rem;
        border-radius: 10px;
        text-align: center;
        font-weight: bold;
        font-size: 1.2rem;
        margin: 1rem 0;
        box-shadow: 0 4px 8px rgba(0, 0, 0, 0.3);
        transition: transform 0.2s;
    }
    
    .prediction-box:hover {
        transform: translateY(-2px);
    }
    
    /* Status badge */
    .status-badge {
        display: inline-block;
        padding: 0.5rem 1rem;
        border-radius: 20px;
        font-weight: bold;
        margin: 0.5rem 0;
    }
    
    /* Camera frame */
    .camera-container {
        border-radius: 10px;
        overflow: hidden;
        box-shadow: 0 4px 8px rgba(0, 0, 0, 0.3);
        border: 2px solid rgba(255, 255, 255, 0.1);
    }
    
    /* Info box */
    .info-box {
        background: rgba(102, 126, 234, 0.1);
        border-left: 4px solid #667eea;
        padding: 1rem;
        border-radius: 5px;
        margin: 1rem 0;
    }
    </style>
""",
    unsafe_allow_html=True,
)

# Navigation Bar
st.markdown(
    """
    <div class="nav-bar">
        <h1 class="nav-title">🔥 IoT Fire Monitoring Dashboard</h1>
        <p class="nav-subtitle">Real-time Fire Detection & Prediction System</p>
    </div>
""",
    unsafe_allow_html=True,
)

# Sidebar Navigation
with st.sidebar:
    st.image("https://img.icons8.com/fluency/96/fire-element.png", width=80)
    st.markdown("## 🧭 Navigation")

    page = st.radio(
        "Select View:",
        ["🏠 Dashboard", "📊 Analytics", "⚙️ Settings", "ℹ️ About"],
        label_visibility="collapsed",
    )

    st.markdown("---")
    st.markdown("### 📡 System Status")
    st.success("✅ Backend Connected")
    st.info("🔄 Auto-refresh: ON")

    st.markdown("---")
    st.markdown("### 🛠️ Quick Actions")
    if st.button("🔄 Refresh Data", use_container_width=True):
        st.rerun()
    if st.button("📥 Download Report", use_container_width=True):
        st.toast("Report downloaded!")
    if st.button("🔔 Alert History", use_container_width=True):
        st.toast("Opening alert history...")

# API endpoints
SENSOR_API = "http://127.0.0.1:8000/sensor-data"
PREDICTION_API = "http://127.0.0.1:8000/fire-prediction"

# Fetch data from backend
try:
    sensor_data = requests.get(SENSOR_API).json()
    prediction = requests.get(PREDICTION_API).json()
    data_loaded = True
except:
    st.error("⚠️ Unable to connect to backend API")
    data_loaded = False

if data_loaded and page == "🏠 Dashboard":
    # Main Dashboard Layout
    col1, col2 = st.columns([1, 1], gap="large")

    # ------------------- Left Side: Sensors -------------------
    with col1:
        st.markdown(
            '<div class="section-header">🛰️ Sensor Monitoring</div>',
            unsafe_allow_html=True,
        )

        # MQ-2 Gas Sensor
        gas_level = sensor_data["mq2_gas"]
        gas_color = (
            "red" if gas_level > 300 else "orange" if gas_level > 150 else "green"
        )

        st.markdown("#### 💨 MQ-2 Gas Sensor")
        fig_gas = go.Figure(
            go.Indicator(
                mode="gauge+number",
                value=gas_level,
                title={"text": "Gas Level (PPM)"},
                gauge={
                    "axis": {"range": [None, 500]},
                    "bar": {"color": gas_color},
                    "steps": [
                        {"range": [0, 150], "color": "lightgray"},
                        {"range": [150, 300], "color": "gray"},
                        {"range": [300, 500], "color": "darkgray"},
                    ],
                    "threshold": {
                        "line": {"color": "red", "width": 4},
                        "thickness": 0.75,
                        "value": 300,
                    },
                },
            )
        )
        fig_gas.update_layout(height=250, margin=dict(l=20, r=20, t=40, b=20))
        st.plotly_chart(fig_gas, use_container_width=True)

        # DHT11 Temperature & Humidity
        st.markdown("#### 🌡️ Temperature & Humidity")
        col_temp, col_hum = st.columns(2)

        with col_temp:
            temp = sensor_data["temperature"]
            temp_color = "red" if temp > 40 else "orange" if temp > 30 else "lightblue"
            st.markdown(
                f"""
                <div class="metric-card" style="border-left-color: {temp_color};">
                    <h2 style="color: {temp_color}; margin: 0;">{temp:.1f}°C</h2>
                    <p style="margin: 0.5rem 0 0 0; opacity: 0.8;">Temperature</p>
                </div>
            """,
                unsafe_allow_html=True,
            )

        with col_hum:
            humidity = sensor_data["humidity"]
            hum_color = "#4CAF50"
            st.markdown(
                f"""
                <div class="metric-card" style="border-left-color: {hum_color};">
                    <h2 style="color: {hum_color}; margin: 0;">{humidity:.1f}%</h2>
                    <p style="margin: 0.5rem 0 0 0; opacity: 0.8;">Humidity</p>
                </div>
            """,
                unsafe_allow_html=True,
            )

        # IR Sensor - Status Badge
        st.markdown("#### 🔥 Infrared Sensor")
        fire_detected = sensor_data["ir_fire"]
        status_color = "#ff4444" if fire_detected else "#666"
        status_bg = (
            "rgba(255, 68, 68, 0.15)" if fire_detected else "rgba(102, 102, 102, 0.15)"
        )
        status_text = "ACTIVE" if fire_detected else "INACTIVE"
        status_icon = "🔴" if fire_detected else "⚫"

        st.markdown(
            f"""
            <div style="
                background: {status_bg}; 
                border-left: 4px solid {status_color}; 
                border-radius: 8px; 
                padding: 1.5rem; 
                margin: 1rem 0;
            ">
                <div style="display: flex; justify-content: space-between; align-items: center;">
                    <div>
                        <div style="font-size: 0.85rem; opacity: 0.7; margin-bottom: 0.5rem;">Detection Status</div>
                        <div style="font-size: 1.4rem; font-weight: bold; color: {status_color};">
                            {status_icon} {status_text}
                        </div>
                    </div>
                </div>
            </div>
        """,
            unsafe_allow_html=True,
        )

        # ESP32 Camera
        st.markdown("#### 📷 Live Camera Feed")
        st.markdown('<div class="camera-container">', unsafe_allow_html=True)

        # Check if YouTube video ID is provided
        if sensor_data.get("youtube_video_id"):
            video_id = sensor_data["youtube_video_id"]
            # Embed YouTube video
            st.markdown(
                f"""
                <iframe width="100%" height="400" 
                src="https://www.youtube.com/embed/{video_id}?autoplay=1&mute=1&loop=1&playlist={video_id}" 
                frameborder="0" 
                allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" 
                allowfullscreen>
                </iframe>
            """,
                unsafe_allow_html=True,
            )
        else:
            # Fallback to image if no video
            st.image(
                sensor_data.get("camera_frame_url", "https://placekitten.com/400/300"),
                use_container_width=True,
            )

        st.markdown("</div>", unsafe_allow_html=True)

    # ------------------- Right Side: Predictions -------------------
    with col2:
        st.markdown(
            '<div class="section-header">🔮 Fire Prediction & Analysis</div>',
            unsafe_allow_html=True,
        )

        # Active Fire Status - Large Alert
        st.markdown("#### 🚨 Active Fire Status")
        active_fire = prediction["is_fire_active"]
        alert_color = "#ff4444" if active_fire else "#00c851"
        alert_text = "🔥 FIRE DETECTED!" if active_fire else "✅ ALL CLEAR"

        st.markdown(
            f"""
            <div style="
                background: {alert_color};
                color: white;
                padding: 2rem;
                border-radius: 15px;
                text-align: center;
                font-size: 2rem;
                font-weight: bold;
                box-shadow: 0 8px 16px rgba(0, 0, 0, 0.3);
                margin-bottom: 2rem;
                animation: pulse 2s infinite;
            ">
                {alert_text}
            </div>
        """,
            unsafe_allow_html=True,
        )

        # IoT Prediction
        st.markdown("#### 🤖 IoT-based Fire Prediction")
        iot_pred = prediction["iot_fire_prediction"]
        iot_colors = {
            "High Risk": "#ff4444",
            "Medium Risk": "#ff8800",
            "Low Risk": "#00c851",
        }
        iot_color = iot_colors.get(iot_pred, "#00c851")

        st.markdown(
            f"""
            <div class="prediction-box" style="background: {iot_color}; color: white;">
                {iot_pred}
            </div>
        """,
            unsafe_allow_html=True,
        )

        # YOLO Prediction
        st.markdown("#### 👁️ YOLO-based Fire Detection")
        yolo_pred = prediction["yolo_fire_prediction"]
        yolo_color = "#ff4444" if yolo_pred == "Fire Detected" else "#00c851"

        st.markdown(
            f"""
            <div class="prediction-box" style="background: {yolo_color}; color: white;">
                {yolo_pred}
            </div>
        """,
            unsafe_allow_html=True,
        )

        # VLM Analysis
        st.markdown("#### 📝 AI Visual Analysis")
        vlm_output = prediction["vlm_output"]
        st.markdown(
            f"""
            <div class="info-box">
                <strong>🤖 Vision Model Output:</strong><br>
                {vlm_output}
            </div>
        """,
            unsafe_allow_html=True,
        )

        # Risk Assessment Summary
        st.markdown("#### 📊 Risk Assessment Summary")
        risk_metrics = {
            "Gas Level": "High" if sensor_data["mq2_gas"] > 300 else "Normal",
            "Temperature": "High" if sensor_data["temperature"] > 40 else "Normal",
            "IR Detection": "Active" if sensor_data["ir_fire"] else "Inactive",
            "Overall Risk": iot_pred,
        }

        for metric, status in risk_metrics.items():
            color = (
                "#ff4444"
                if status in ["High", "Active", "High Risk"]
                else "#ffa500" if "Medium" in status else "#00c851"
            )
            st.markdown(
                f"""
                <div style="display: flex; justify-content: space-between; padding: 0.5rem; margin: 0.3rem 0; background: rgba(255,255,255,0.05); border-radius: 5px;">
                    <span>{metric}:</span>
                    <span class="status-badge" style="background: {color}; color: white; padding: 0.2rem 0.8rem;">{status}</span>
                </div>
            """,
                unsafe_allow_html=True,
            )

elif page == "📊 Analytics":
    st.markdown(
        '<div class="section-header">📊 Analytics Dashboard</div>',
        unsafe_allow_html=True,
    )
    st.info("📈 Analytics features coming soon!")

elif page == "⚙️ Settings":
    st.markdown(
        '<div class="section-header">⚙️ System Settings</div>', unsafe_allow_html=True
    )
    st.info("🔧 Settings panel coming soon!")

elif page == "ℹ️ About":
    st.markdown(
        '<div class="section-header">ℹ️ About This System</div>', unsafe_allow_html=True
    )
    st.markdown(
        """
    ### IoT Fire Monitoring Dashboard
    
    This system combines multiple technologies for comprehensive fire detection:
    
    - **MQ-2 Gas Sensor**: Detects combustible gases
    - **DHT11**: Monitors temperature and humidity
    - **IR Sensor**: Detects infrared radiation from flames
    - **ESP32 Camera**: Visual monitoring with YOLO detection
    - **AI Models**: Advanced prediction using IoT data and computer vision
    
    **Version**: 1.0.0  
    **Last Updated**: 2026
    """
    )

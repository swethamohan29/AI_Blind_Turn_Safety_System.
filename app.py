
import streamlit as st
import plotly.graph_objects as go
from datetime import datetime

# ==================================================
# 1. PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="Blind Turn Safety System",
    page_icon="🚗",
    layout="wide"
)

# ==================================================
# 2. CUSTOM DESIGN
# ==================================================

st.markdown("""
<style>
.stApp {
    background-color: #101827;
}

h1, h2, h3, p, label {
    color: #f8fafc;
}

[data-testid="stMetric"] {
    background-color: #1e293b;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #475569;
}

[data-testid="stMetricLabel"],
[data-testid="stMetricValue"],
[data-testid="stMetricDelta"] {
    color: white !important;
}

[data-testid="stSidebar"] {
    background-color: #1e293b;
}

.stAlert {
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)

# ==================================================
# 3. SESSION STATE
# ==================================================

if "alert_history" not in st.session_state:
    st.session_state.alert_history = []

if "last_record" not in st.session_state:
    st.session_state.last_record = None

# ==================================================
# 4. HEADER
# ==================================================

st.title("🚗 AI-Based Blind-Turn Accident Prediction")

st.subheader(
    "Smart Road Safety Monitoring and Early Warning System"
)

st.info(
    "Simulation Mode: Enter vehicle distances and speeds "
    "to calculate possible collision risk at a blind turn."
)

# ==================================================
# 5. SIDEBAR CONTROLS
# ==================================================

st.sidebar.title("⚙️ Simulation Controls")

st.sidebar.subheader("🔵 Vehicle A")

distance_a = st.sidebar.slider(
    "Distance from blind turn (m)",
    10, 200, 80
)

speed_a = st.sidebar.slider(
    "Vehicle A Speed (km/h)",
    10, 100, 50
)

st.sidebar.divider()

st.sidebar.subheader("🟠 Vehicle B")

distance_b = st.sidebar.slider(
    "Distance from blind turn (m)",
    10, 200, 100
)

speed_b = st.sidebar.slider(
    "Vehicle B Speed (km/h)",
    10, 100, 40
)

st.sidebar.divider()

st.sidebar.subheader("🛡️ Safety Settings")

warning_threshold = st.sidebar.slider(
    "Warning time difference (seconds)",
    2, 10, 5
)

# ==================================================
# 6. ARRIVAL TIME CALCULATION
# ==================================================

speed_a_ms = speed_a / 3.6
speed_b_ms = speed_b / 3.6

time_a = distance_a / speed_a_ms
time_b = distance_b / speed_b_ms

time_difference = abs(time_a - time_b)

# ==================================================
# 7. ACCIDENT RISK PREDICTION
# ==================================================

if time_difference <= 2:

    risk = "HIGH RISK"

    risk_message = (
        "Danger! Both vehicles may reach the blind turn "
        "at nearly the same time."
    )

    risk_color = "🔴"

elif time_difference <= warning_threshold:

    risk = "MEDIUM RISK"

    risk_message = (
        "Warning! Vehicle arrival times are close. "
        "Reduce speed and proceed carefully."
    )

    risk_color = "🟡"

else:

    risk = "LOW RISK"

    risk_message = (
        "Low collision risk in this simulation. "
        "Continue carefully."
    )

    risk_color = "🟢"

# ==================================================
# 8. LIVE VEHICLE MONITORING
# ==================================================

st.markdown("## 📊 Live Vehicle Monitoring")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Vehicle A Arrival Time",
        f"{time_a:.2f} sec"
    )

with col2:
    st.metric(
        "Vehicle B Arrival Time",
        f"{time_b:.2f} sec"
    )

with col3:
    st.metric(
        "Arrival Time Difference",
        f"{time_difference:.2f} sec"
    )

st.divider()

# ==================================================
# 9. ACCIDENT RISK STATUS
# ==================================================

st.markdown("## 🚨 Accident Risk Prediction")

st.subheader(f"{risk_color} {risk}")

if risk == "HIGH RISK":

    st.error(risk_message)

elif risk == "MEDIUM RISK":

    st.warning(risk_message)

else:

    st.success(risk_message)

# ==================================================
# 10. BLIND TURN ROAD SIMULATION
# ==================================================

st.markdown("## 🛣️ Blind-Turn Road Simulation")

fig = go.Figure()

# Road path

road_x = [0, 4, 5, 6, 10]
road_y = [0, 0, 1, 2, 2]

fig.add_trace(go.Scatter(
    x=road_x,
    y=road_y,
    mode="lines",
    line=dict(
        color="#64748b",
        width=45
    ),
    hoverinfo="skip",
    showlegend=False
))

# Road centre line

fig.add_trace(go.Scatter(
    x=road_x,
    y=road_y,
    mode="lines",
    line=dict(
        color="white",
        width=2,
        dash="dash"
    ),
    hoverinfo="skip",
    showlegend=False
))

# Vehicle positions

position_a = max(
    0.3,
    min(3.8, 4 - distance_a / 55)
)

position_b = max(
    6.2,
    min(9.7, 6 + distance_b / 55)
)

# Vehicle A

fig.add_trace(go.Scatter(
    x=[position_a],
    y=[0],
    mode="markers+text",
    marker=dict(
        size=24,
        color="#2563eb",
        line=dict(color="white", width=2)
    ),
    text=["Vehicle A"],
    textposition="bottom center",
    textfont=dict(color="#111827", size=14),
    name="Vehicle A"
))

# Vehicle B

fig.add_trace(go.Scatter(
    x=[position_b],
    y=[2],
    mode="markers+text",
    marker=dict(
        size=24,
        color="#f97316",
        line=dict(color="white", width=2)
    ),
    text=["Vehicle B"],
    textposition="top center",
    textfont=dict(color="#111827", size=14),
    name="Vehicle B"
))

# Blind turn label

fig.add_annotation(
    x=5,
    y=1,
    text="BLIND TURN",
    showarrow=True,
    arrowhead=2,
    ax=0,
    ay=-65,
    font=dict(color="#111827", size=14)
)

fig.update_layout(
    height=420,
    plot_bgcolor="#f8fafc",
    paper_bgcolor="#f8fafc",
    xaxis=dict(
        visible=False,
        range=[-1, 11]
    ),
    yaxis=dict(
        visible=False,
        range=[-1.5, 3.5]
    ),
    margin=dict(
        l=20,
        r=20,
        t=40,
        b=20
    ),
    showlegend=False
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# ==================================================
# 11. PREDICTION DETAILS
# ==================================================

st.markdown("## 📋 Prediction Details")

col1, col2 = st.columns(2)

with col1:

    st.write("### 🔵 Vehicle A")

    st.write(f"Distance: {distance_a} metres")

    st.write(f"Speed: {speed_a} km/h")

    st.write(f"Arrival time: {time_a:.2f} seconds")

with col2:

    st.write("### 🟠 Vehicle B")

    st.write(f"Distance: {distance_b} metres")

    st.write(f"Speed: {speed_b} km/h")

    st.write(f"Arrival time: {time_b:.2f} seconds")

st.write(
    f"**Difference in arrival time:** "
    f"{time_difference:.2f} seconds"
)

st.write(f"**Predicted risk level:** {risk}")

# ==================================================
# 12. VEHICLE ARRIVAL-TIME ANALYSIS CHART
# ==================================================

st.divider()

st.markdown("## 📈 Vehicle Arrival-Time Analysis")

chart = go.Figure()

chart.add_trace(go.Bar(
    x=["Vehicle A", "Vehicle B"],
    y=[time_a, time_b],
    marker_color=["#2563eb", "#f97316"],
    text=[
        f"{time_a:.2f} sec",
        f"{time_b:.2f} sec"
    ],
    textposition="outside",
    name="Arrival Time"
))

chart.update_layout(
    title="Estimated Time to Reach the Blind Turn",
    xaxis_title="Vehicles",
    yaxis_title="Arrival Time (seconds)",
    height=400,
    plot_bgcolor="#f8fafc",
    paper_bgcolor="#f8fafc",
    font=dict(color="#111827"),
    showlegend=False
)

st.plotly_chart(
    chart,
    use_container_width=True
)

st.info(
    f"The difference between the two vehicle arrival "
    f"times is {time_difference:.2f} seconds."
)

# ==================================================
# 13. SAFETY RECOMMENDATIONS
# ==================================================

st.markdown("## 🛡️ Recommended Safety Action")

if risk == "HIGH RISK":

    st.error(
        "🚨 HIGH ALERT: Slow down immediately. "
        "Avoid entering the blind turn until it is safe."
    )

elif risk == "MEDIUM RISK":

    st.warning(
        "⚠️ CAUTION: Reduce speed and check for "
        "approaching vehicles before entering the turn."
    )

else:

    st.success(
        "✅ LOW RISK: Maintain a safe speed and "
        "continue carefully."
    )

# ==================================================
# 14. SAFETY ALERT HISTORY
# ==================================================

st.divider()

st.markdown("## 📜 Safety Alert History")

current_record = (
    distance_a,
    speed_a,
    distance_b,
    speed_b,
    warning_threshold
)

if st.session_state.last_record != current_record:

    st.session_state.alert_history.append({

        "Time": datetime.now().strftime("%H:%M:%S"),

        "Vehicle A": f"{distance_a} m, {speed_a} km/h",

        "Vehicle B": f"{distance_b} m, {speed_b} km/h",

        "Arrival Difference": f"{time_difference:.2f} sec",

        "Risk Level": risk

    })

    st.session_state.last_record = current_record

if st.session_state.alert_history:

    st.dataframe(
        st.session_state.alert_history,
        use_container_width=True,
        hide_index=True
    )

    if st.button("🗑️ Clear Alert History"):

        st.session_state.alert_history = []

        st.session_state.last_record = current_record

        st.rerun()

else:

    st.info("No safety alerts recorded yet.")

# ==================================================
# 15. FOOTER
# ==================================================

st.divider()

st.caption(
    "AI-Based Blind-Turn Accident Prediction and Early Warning System"
)

st.caption(
    "Software Simulation Prototype | Road Safety Hackathon 2027"
)

st.caption(
    "Note: This prototype uses a simplified time-to-arrival "
    "calculation. It is not a validated real-world collision "
    "prediction system."
)

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import joblib
import numpy as np

st.set_page_config(layout="wide", page_title="Smart Railway System")

# ====================== BACKGROUND + UI ======================
st.markdown("""
<style>

/* Soft Gradient Background */
.stApp {
    background: linear-gradient(to right, #eef2f7, #ffffff);
}

/* Fixed Title */
.main-header {
    font-size: 34px;
    font-weight: bold;
    text-align: center;
    color: #1f2937;
    padding: 15px;
    background-color: #ffffff;
    border-radius: 10px;
    box-shadow: 0px 4px 15px rgba(0,0,0,0.1);
    margin-bottom: 20px;
}

/* Section Titles */
.section-title {
    font-size: 22px;
    font-weight: 600;
    color: #1f2937;
    margin-top: 15px;
    margin-bottom: 10px;
}

/* Sidebar Styling */
section[data-testid="stSidebar"] {
    background-color: #1f2937;
}

section[data-testid="stSidebar"] * {
    color: white !important;
}

</style>
""", unsafe_allow_html=True)

# ====================== TITLE ======================
st.markdown('<div class="main-header">🚆 Smart Railway Resource Planning System</div>', unsafe_allow_html=True)

# ====================== LOAD DATA ======================
df = pd.read_csv("railway_data.csv")
model, le = joblib.load("demand_model.pkl")

# Fully static plots
PLOT_CONFIG = {
    "staticPlot": True,
    "displayModeBar": False
}

# ====================== SIDEBAR ======================
st.sidebar.title("🚆 Railway Planner")

menu = st.sidebar.radio(
    "Navigation",
    ["📊 Dashboard", "📈 Demand Analysis", "🔮 Prediction", "🚦 Platform Monitor"]
)

st.sidebar.markdown("---")
st.sidebar.info("AI-Based Resource Optimization System")

# ====================== DASHBOARD ======================
if menu == "📊 Dashboard":

    st.markdown('<div class="section-title">System Overview</div>', unsafe_allow_html=True)

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Records", len(df))
    col2.metric("Avg Demand", int(df["Passenger_Count"].mean()))
    col3.metric("Peak Demand", df["Passenger_Count"].max())
    col4.metric("Avg Coaches", int(df["Coaches"].mean()))

    route_demand = df.groupby("Route")["Passenger_Count"].mean().reset_index()

    fig = px.bar(route_demand, x="Route", y="Passenger_Count")
    fig.update_traces(marker_color="#1f2937")
    fig.update_layout(plot_bgcolor="white", paper_bgcolor="white")

    st.plotly_chart(fig, use_container_width=True, config=PLOT_CONFIG)

# ====================== DEMAND ANALYSIS ======================
elif menu == "📈 Demand Analysis":

    st.markdown('<div class="section-title">Demand by Hour</div>', unsafe_allow_html=True)

    hour_demand = df.groupby("Hour")["Passenger_Count"].mean().reset_index()

    fig1 = px.line(hour_demand, x="Hour", y="Passenger_Count", markers=True)

    fig1.update_traces(
        line=dict(color="#1e3a8a", width=4),
        marker=dict(size=10, color="#2563eb")
    )

    fig1.update_layout(plot_bgcolor="white", paper_bgcolor="white")

    st.plotly_chart(fig1, use_container_width=True, config=PLOT_CONFIG)

    st.markdown('<div class="section-title">Demand Heatmap</div>', unsafe_allow_html=True)

    pivot = df.pivot_table(values="Passenger_Count",
                           index="Route",
                           columns="Hour",
                           aggfunc="mean")

    fig2 = px.imshow(pivot,
                     aspect="auto",
                     color_continuous_scale="YlOrRd")

    fig2.update_layout(plot_bgcolor="white", paper_bgcolor="white")

    st.plotly_chart(fig2, use_container_width=True, config=PLOT_CONFIG)

# ====================== PREDICTION ======================
elif menu == "🔮 Prediction":

    st.markdown('<div class="section-title">Demand Forecasting</div>', unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    route_input = col1.selectbox("Route", df["Route"].unique())
    hour_input = col2.slider("Hour", 6, 22, 10)
    coaches_input = col3.slider("Coaches", 8, 20, 12)

    weekend_input = st.selectbox("Weekend?", [0, 1])
    holiday_input = st.selectbox("Holiday?", [0, 1])

    if st.button("Predict Demand"):

        route_encoded = le.transform([route_input])[0]

        prediction = model.predict([[route_encoded,
                                     hour_input,
                                     weekend_input,
                                     holiday_input,
                                     coaches_input]])[0]

        capacity = coaches_input * 72
        utilization = (prediction / capacity) * 100

        colX, colY, colZ = st.columns(3)
        colX.metric("Predicted", int(prediction))
        colY.metric("Capacity", capacity)
        colZ.metric("Utilization %", f"{utilization:.1f}%")

        # Bar Chart
        fig = go.Figure()
        fig.add_bar(x=["Passengers"], y=[prediction],
                    name="Demand", marker_color="#ef4444")
        fig.add_bar(x=["Passengers"], y=[capacity],
                    name="Capacity", marker_color="#22c55e")

        fig.update_layout(barmode="group",
                          plot_bgcolor="white",
                          paper_bgcolor="white")

        st.plotly_chart(fig, use_container_width=True, config=PLOT_CONFIG)

        # Pie Chart
        remaining_capacity = max(capacity - prediction, 0)

        pie_fig = go.Figure(data=[go.Pie(
            labels=["Passengers", "Remaining Capacity"],
            values=[prediction, remaining_capacity],
            marker=dict(colors=["#ef4444", "#22c55e"])
        )])

        pie_fig.update_layout(
            title="Passenger vs Remaining Capacity",
            paper_bgcolor="white",
            plot_bgcolor="white"
        )

        st.plotly_chart(pie_fig, use_container_width=True, config=PLOT_CONFIG)

        # Recommendation
        if utilization > 120:
            st.error("🚨 Critical Overcrowding! Add Special Train.")
        elif utilization > 90:
            st.warning("⚠️ Add Extra Coaches.")
        else:
            st.success("✅ Resources Are Optimal.")

# ====================== PLATFORM MONITOR ======================
elif menu == "🚦 Platform Monitor":

    st.markdown('<div class="section-title">Platform Conflict Detection</div>', unsafe_allow_html=True)

    conflict = df.groupby(["Platform", "Hour"]).size().reset_index(name="Count")
    conflict = conflict[conflict["Count"] > 3]

    if not conflict.empty:
        st.warning("⚠️ Congestion Detected")
        st.dataframe(conflict)
    else:
        st.success("✅ No Major Platform Conflicts")
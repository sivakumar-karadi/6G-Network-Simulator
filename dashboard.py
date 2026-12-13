
import streamlit as st
import numpy as np
import pandas as pd
import plotly.express as px
import joblib

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="6G Network Simulator",
    page_icon="📡",
    layout="wide"
)

# ==========================================
# 2. CUSTOM DARK THEME
# ==========================================

st.markdown("""
<style>

/* Main dashboard */
.stApp {
    background: linear-gradient(135deg, #080d1b, #111a30);
    color: #f8fafc;
}

/* General text visibility */
.stApp p,
.stApp label,
.stApp li,
.stMarkdown,
[data-testid="stWidgetLabel"],
[data-testid="stWidgetLabel"] p,
[data-testid="stCaptionContainer"],
[data-testid="stSlider"] label {
    color: #f1f5f9 !important;
}

/* Headings */
h1, h2, h3, h4 {
    color: #38bdf8 !important;
}

/* Metric cards */
div[data-testid="stMetric"] {
    background: linear-gradient(135deg, #172554, #312e81);
    padding: 20px;
    border-radius: 15px;
    border: 1px solid #38bdf8;
}

div[data-testid="stMetricLabel"],
div[data-testid="stMetricLabel"] p {
    color: #e2e8f0 !important;
}

div[data-testid="stMetricValue"] {
    color: #67e8f9 !important;
}

/* Input fields */
.stTextInput input,
.stNumberInput input {
    color: #111827 !important;
    background-color: #ffffff !important;
    border: 1px solid #94a3b8 !important;
}

.stTextInput input::placeholder {
    color: #64748b !important;
    opacity: 1 !important;
}

/* Dropdown */
div[data-testid="stSelectbox"] div[data-baseweb="select"] > div {
    background-color: #ffffff !important;
    color: #111827 !important;
}

div[data-testid="stSelectbox"] div[data-baseweb="select"] * {
    color: #111827 !important;
}

/* Dropdown menu */
div[data-baseweb="popover"] ul {
    background-color: #ffffff !important;
}

div[data-baseweb="popover"] li {
    color: #111827 !important;
}

/* Slider */
[data-testid="stSlider"] {
    color: #f8fafc !important;
}

[data-testid="stSlider"] [data-testid="stThumbValue"] {
    color: #7dd3fc !important;
}

/* Data table */
div[data-testid="stDataFrame"] {
    border: 1px solid #38bdf8;
    border-radius: 10px;
}

/* Captions */
[data-testid="stCaptionContainer"] {
    color: #cbd5e1 !important;
}

/* Buttons */
.stButton button {
    color: #ffffff !important;
    background: linear-gradient(90deg, #2563eb, #7c3aed);
    border: 1px solid #60a5fa;
    border-radius: 9px;
}

/* Info, warning and success messages */
div[data-testid="stAlert"] p {
    color: inherit !important;
}

/* Divider */
hr {
    border-color: #334155;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 3. DASHBOARD HEADER
# ==========================================

st.title("📡 5G/6G Network Simulator")

st.write(
    "Interactive Network Performance Monitoring Dashboard"
)

st.caption(
    "Synthetic Network Simulation | Real-time Dashboard Interface"
)

st.divider()


# ==========================================
# 4. GENERATE NETWORK DATA
# ==========================================

number_of_users = 50

np.random.seed(42)

latency = np.random.uniform(5, 100, number_of_users)

download_speed = np.random.uniform(
    10, 500, number_of_users
)

network_data = pd.DataFrame({
    "User_ID": range(1, number_of_users + 1),
    "Latency_ms": latency,
    "Download_Speed_Mbps": download_speed
})


# ==========================================
# 5. CLASSIFY NETWORK LATENCY
# ==========================================

def classify_latency(value):

    if value < 30:
        return "Low"

    elif value <= 60:
        return "Medium"

    else:
        return "High"


network_data["Latency_Category"] = (
    network_data["Latency_ms"].apply(classify_latency)
)


# ==========================================
# 6. PERFORMANCE METRICS
# ==========================================

average_latency = network_data["Latency_ms"].mean()

average_speed = network_data["Download_Speed_Mbps"].mean()

maximum_latency = network_data["Latency_ms"].max()


# ==========================================
# 7. DISPLAY PERFORMANCE METRICS
# ==========================================

st.subheader("📊 Network Performance")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Users",
    number_of_users
)

col2.metric(
    "Average Latency",
    f"{average_latency:.2f} ms"
)

col3.metric(
    "Average Download Speed",
    f"{average_speed:.2f} Mbps"
)

st.divider()


# ==========================================
# 8. NETWORK ANALYTICS
# ==========================================

st.subheader("📈 Network Analytics")

chart1, chart2 = st.columns(2)

with chart1:

    st.write("Latency Distribution")

    fig_latency = px.histogram(
        network_data,
        x="Latency_ms",
        nbins=10,
        title="Latency Distribution",
        color_discrete_sequence=["#38bdf8"]
    )

    fig_latency.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font_color="white"
    )

    st.plotly_chart(fig_latency, width="stretch")


with chart2:

    st.write("Download Speed Distribution")

    fig_speed = px.histogram(
        network_data,
        x="Download_Speed_Mbps",
        nbins=10,
        title="Download Speed Distribution",
        color_discrete_sequence=["#a78bfa"]
    )

    fig_speed.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font_color="white"
    )

    st.plotly_chart(fig_speed, width="stretch")


# ==========================================
# 9. LATENCY CATEGORY ANALYSIS
# ==========================================

st.divider()

st.subheader("🌐 Latency Category Analysis")

category_count = (
    network_data["Latency_Category"]
    .value_counts()
    .reindex(["Low", "Medium", "High"], fill_value=0)
    .reset_index()
)

category_count.columns = ["Latency_Category", "Users"]

fig_category = px.bar(
    category_count,
    x="Latency_Category",
    y="Users",
    color="Latency_Category",
    color_discrete_map={
        "Low": "#22c55e",
        "Medium": "#facc15",
        "High": "#ef4444"
    },
    text="Users",
    title="Users by Latency Category"
)

fig_category.update_layout(
    template="plotly_dark",
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font_color="white",
    showlegend=False
)

st.plotly_chart(fig_category, width="stretch")


# ==========================================
# 10. USER FILTERING AND SEARCH
# ==========================================

st.divider()

st.subheader("👥 Network User Details")

filter_col1, filter_col2 = st.columns(2)

with filter_col1:

    selected_quality = st.selectbox(
        "Filter by Latency Category",
        ["All", "Low", "Medium", "High"]
    )

with filter_col2:

    search_user = st.text_input(
        "🔍 Search by User ID",
        placeholder="Enter User ID (e.g. 10)"
    )


# ==========================================
# 11. PERFORMANCE FILTERS
# ==========================================

st.subheader("⚙️ Performance Filters")

filter_col3, filter_col4 = st.columns(2)

with filter_col3:

    max_latency = st.slider(
        "Maximum Latency (ms)",
        min_value=5.0,
        max_value=100.0,
        value=100.0,
        step=1.0
    )

with filter_col4:

    min_speed = st.slider(
        "Minimum Download Speed (Mbps)",
        min_value=10.0,
        max_value=500.0,
        value=10.0,
        step=5.0
    )


# ==========================================
# 12. APPLY ALL FILTERS
# ==========================================

filtered_data = network_data.copy()

if selected_quality != "All":

    filtered_data = filtered_data[
        filtered_data["Latency_Category"] == selected_quality
    ]

filtered_data = filtered_data[
    (filtered_data["Latency_ms"] <= max_latency) &
    (filtered_data["Download_Speed_Mbps"] >= min_speed)
]

if search_user:

    if search_user.isdigit():

        filtered_data = filtered_data[
            filtered_data["User_ID"] == int(search_user)
        ]

    else:

        st.warning("Please enter a valid numeric User ID.")


# ==========================================
# 13. DISPLAY USER DATA
# ==========================================

st.write(f"Displaying {len(filtered_data)} users")

st.dataframe(
    filtered_data,
    width="stretch",
    hide_index=True
)


# ==========================================
# 14. PROJECT INFORMATION
# ==========================================

st.divider()

st.markdown(
    """
    <div style="text-align:center; color:#cbd5e1;">
        📡 5G/6G Network Simulator |
        Educational Synthetic Network Simulation
        <br>
        This project does not measure a real 5G/6G radio network.
    </div>
    """,
    unsafe_allow_html=True
)


# ==========================================
# 15. MACHINE LEARNING NETWORK PREDICTION
# ==========================================

st.divider()

st.subheader("🤖 ML Network Quality Prediction")

st.write(
    "Predict network quality using our trained "
    "Random Forest Machine Learning model."
)

@st.cache_resource
def load_network_model():
    return joblib.load("network_quality_model.pkl")


try:

    model = load_network_model()

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("**Enter Latency (ms)**")

        st.caption(
            "Network response time. Lower latency generally means faster responses."
        )

        input_latency = st.number_input(
            "Latency Value",
            min_value=5.0,
            max_value=100.0,
            value=20.0,
            step=1.0,
            label_visibility="collapsed"
        )

    with col2:

        st.markdown("**Enter Download Speed (Mbps)**")

        st.caption(
            "How quickly your device receives data. Higher values mean faster downloads."
        )

        input_speed = st.number_input(
            "Download Speed Value",
            min_value=10.0,
            max_value=500.0,
            value=300.0,
            step=5.0,
            label_visibility="collapsed"
        )

    if st.button("🔍 Predict Network Quality"):

        input_data = pd.DataFrame({
            "Latency_ms": [input_latency],
            "Download_Speed_Mbps": [input_speed]
        })

        prediction = model.predict(input_data)[0]

        probabilities = model.predict_proba(input_data)[0]

        st.markdown("### Prediction Result")

        if prediction == "High":
            st.success("🟢 High Network Quality")

        elif prediction == "Medium":
            st.warning("🟡 Medium Network Quality")

        else:
            st.error("🔴 Low Network Quality")

        st.write("### Prediction Confidence")

        confidence_data = pd.DataFrame({
            "Network Quality": model.classes_,
            "Confidence (%)": probabilities * 100
        })

        st.bar_chart(
            confidence_data.set_index("Network Quality")
        )

except FileNotFoundError:

    st.error(
        "Model file not found. Please run train_model.py first."
    )


# ==========================================
# 16. SIMULATED NETWORK OPTIMIZATION
# ==========================================

st.divider()

st.subheader("🚀 Network Optimization Engine")

st.write(
    "Analyze network conditions and simulate improvements "
    "using rule-based optimization techniques."
)

st.info(
    "This feature demonstrates simulated optimization. "
    "It does not modify a real network."
)

opt_col1, opt_col2 = st.columns(2)

with opt_col1:

    st.markdown("**Enter Network Latency (ms)**")

    st.caption(
        "Time taken for network communication. Lower values generally indicate faster responses."
    )

    optimization_latency = st.number_input(
        "Optimization Latency Value",
        min_value=5.0,
        max_value=100.0,
        value=85.0,
        step=1.0,
        key="optimization_latency",
        label_visibility="collapsed"
    )

with opt_col2:

    st.markdown("**Enter Download Speed (Mbps)**")

    st.caption(
        "Amount of data received per second. Higher values generally mean faster downloads."
    )

    optimization_speed = st.number_input(
        "Optimization Speed Value",
        min_value=10.0,
        max_value=500.0,
        value=50.0,
        step=5.0,
        key="optimization_speed",
        label_visibility="collapsed"
    )


# Initialize optimization result storage

if "optimization_result" not in st.session_state:
    st.session_state.optimization_result = None

if "optimization_history" not in st.session_state:
    st.session_state.optimization_history = []

if "last_saved_optimization" not in st.session_state:
    st.session_state.last_saved_optimization = None


# Run optimization

if st.button("⚡ Run Network Optimization"):

    original_latency = optimization_latency
    original_speed = optimization_speed

    optimized_latency = original_latency
    optimized_speed = original_speed

    recommendations = []

    # Latency optimization

    if original_latency > 60:

        optimized_latency = original_latency * 0.80

        recommendations.append(
            "High latency detected: Simulate congestion reduction."
        )

    elif original_latency > 30:

        optimized_latency = original_latency * 0.90

        recommendations.append(
            "Moderate latency: Simulate routing optimization."
        )

    else:

        recommendations.append(
            "Latency is already within a good range."
        )

    # Download speed optimization

    if original_speed < 100:

        optimized_speed = original_speed * 1.25

        recommendations.append(
            "Low download speed: Simulate bandwidth allocation."
        )

    elif original_speed < 200:

        optimized_speed = original_speed * 1.10

        recommendations.append(
            "Moderate download speed: Simulate resource balancing."
        )

    else:

        recommendations.append(
            "Download speed is already good."
        )

    # Apply simulation limits

    optimized_latency = max(5, optimized_latency)
    optimized_speed = min(500, optimized_speed)

    # Calculate improvement percentages

    latency_improvement = (
        (original_latency - optimized_latency)
        / original_latency
    ) * 100

    speed_improvement = (
        (optimized_speed - original_speed)
        / original_speed
    ) * 100

    # Save latest result in session state

    st.session_state.optimization_result = {
        "Latency Before (ms)": original_latency,
        "Latency After (ms)": optimized_latency,
        "Speed Before (Mbps)": original_speed,
        "Speed After (Mbps)": optimized_speed,
        "Latency Reduction (%)": latency_improvement,
        "Speed Improvement (%)": speed_improvement,
        "Recommendations": recommendations
    }

    # Display recommendations

    st.divider()

    st.markdown("### 🔍 Optimization Recommendations")

    for recommendation in recommendations:

        st.write("•", recommendation)

    # Display optimization results

    st.markdown("### 📊 Optimization Results")

    result_col1, result_col2 = st.columns(2)

    with result_col1:

        st.metric(
            "Optimized Latency",
            f"{optimized_latency:.2f} ms",
            delta=f"-{latency_improvement:.2f}%",
            delta_color="normal"
        )

    with result_col2:

        st.metric(
            "Optimized Download Speed",
            f"{optimized_speed:.2f} Mbps",
            delta=f"+{speed_improvement:.2f}%",
            delta_color="normal"
        )

    # Before and after comparison

    st.markdown("### 📈 Before vs After Comparison")

    latency_comparison = pd.DataFrame({
        "Stage": ["Before", "After"],
        "Latency (ms)": [
            original_latency,
            optimized_latency
        ]
    })

    speed_comparison = pd.DataFrame({
        "Stage": ["Before", "After"],
        "Download Speed (Mbps)": [
            original_speed,
            optimized_speed
        ]
    })

    chart_col1, chart_col2 = st.columns(2)

    with chart_col1:

        latency_chart = px.bar(
            latency_comparison,
            x="Stage",
            y="Latency (ms)",
            color="Stage",
            title="Latency Comparison",
            color_discrete_map={
                "Before": "#ef4444",
                "After": "#22c55e"
            },
            text_auto=".2f"
        )

        latency_chart.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_color="white",
            showlegend=False
        )

        st.plotly_chart(
            latency_chart,
            width="stretch"
        )

    with chart_col2:

        speed_chart = px.bar(
            speed_comparison,
            x="Stage",
            y="Download Speed (Mbps)",
            color="Stage",
            title="Download Speed Comparison",
            color_discrete_map={
                "Before": "#ef4444",
                "After": "#22c55e"
            },
            text_auto=".2f"
        )

        speed_chart.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_color="white",
            showlegend=False
        )

        st.plotly_chart(
            speed_chart,
            width="stretch"
        )

    st.success("Network optimization simulation completed!")


# ==========================================
# 17. NETWORK OPTIMIZATION HISTORY
# ==========================================

st.divider()

st.subheader("📚 Network Optimization History")

st.write(
    "Review previous optimization simulations "
    "and compare their performance improvements."
)

if st.button("➕ Save Current Optimization"):

    result = st.session_state.optimization_result

    if result is None:

        st.warning("Run an optimization before saving.")

    elif (
        st.session_state.last_saved_optimization == result
    ):

        st.warning(
            "This optimization has already been saved. "
            "Run a new optimization before saving again."
        )

    else:

        history_record = {
            "Latency Before (ms)": result["Latency Before (ms)"],
            "Latency After (ms)": result["Latency After (ms)"],
            "Speed Before (Mbps)": result["Speed Before (Mbps)"],
            "Speed After (Mbps)": result["Speed After (Mbps)"],
            "Latency Reduction (%)": result["Latency Reduction (%)"],
            "Speed Improvement (%)": result["Speed Improvement (%)"]
        }

        st.session_state.optimization_history.append(
            history_record
        )

        st.session_state.last_saved_optimization = result.copy()

        st.success("Optimization record saved successfully!")


# Display optimization history

if st.session_state.optimization_history:

    history_df = pd.DataFrame(
        st.session_state.optimization_history
    )

    st.dataframe(
        history_df,
        width="stretch",
        hide_index=True
    )

    st.metric(
        "Total Optimization Runs",
        len(history_df)
    )

    st.markdown("### 📈 Optimization History Analytics")

    history_chart = px.line(
        history_df.reset_index(),
        x="index",
        y=[
            "Latency Before (ms)",
            "Latency After (ms)"
        ],
        markers=True,
        title="Latency Across Optimization Runs"
    )

    history_chart.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font_color="white",
        xaxis_title="Optimization Run",
        yaxis_title="Latency (ms)"
    )

    st.plotly_chart(
        history_chart,
        width="stretch"
    )

else:

    st.info(
        "No optimization history yet. "
        "Run an optimization and save the result."
    )

st.caption(
    "Note: Optimization history is stored in the current "
    "Streamlit session and is not permanent database storage."
)


import streamlit as st
import pandas as pd
import numpy as np
import joblib
import plotly.express as px
import plotly.graph_objects as go

# ---------------------------------------------
# PAGE CONFIGURATION
# ---------------------------------------------
st.set_page_config(
    page_title="AirGuard AI",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------------------------------------
# LOAD EXISTING TRAINED MODEL
# ---------------------------------------------

from huggingface_hub import hf_hub_download

@st.cache_resource
def load_model():
    model_path = hf_hub_download(
        repo_id="mesoham/airguard-model",
        filename="airguard_model.joblib"
    )
    return joblib.load(model_path)

try:
    model = load_model()
except Exception as e:
    st.error("Unable to load the trained model.")
    st.code(str(e))
    st.stop()


# ---------------------------------------------
# LIQUID GLASS DESIGN
# ---------------------------------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

:root {
    --green: #176b4b;
    --mint: #dff7e9;
    --dark: #153c2e;
    --text: #203b30;
}

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background:
        radial-gradient(ellipse at 5% 5%, #d9f8e8 0%, transparent 38%),
        radial-gradient(ellipse at 95% 20%, #dceeff 0%, transparent 35%),
        radial-gradient(ellipse at 50% 100%, #e5f4dc 0%, transparent 40%),
        #f5faf7;
    color: var(--text);
}

[data-testid="stHeader"] {
    background: transparent;
}

[data-testid="stSidebar"] {
    background: rgba(255,255,255,0.52);
    backdrop-filter: blur(25px);
    -webkit-backdrop-filter: blur(25px);
    border-right: 1px solid rgba(255,255,255,0.8);
}

[data-testid="stSidebar"] > div:first-child {
    background: transparent;
}

.block-container {
    padding-top: 2.5rem;
    padding-bottom: 3rem;
    max-width: 1450px;
}

.glass-card {
    background: rgba(255,255,255,0.52);
    border: 1px solid rgba(255,255,255,0.85);
    border-radius: 25px;
    padding: 25px;
    box-shadow: 0 8px 32px rgba(39, 89, 62, 0.08);
    backdrop-filter: blur(22px);
    -webkit-backdrop-filter: blur(22px);
    margin-bottom: 18px;
}

.hero {
    background: linear-gradient(
        125deg,
        rgba(255,255,255,0.75),
        rgba(216,247,228,0.62),
        rgba(221,239,255,0.62)
    );
    border: 1px solid rgba(255,255,255,0.9);
    border-radius: 30px;
    padding: 38px;
    box-shadow: 0 12px 40px rgba(45, 100, 69, 0.10);
    backdrop-filter: blur(28px);
    -webkit-backdrop-filter: blur(28px);
    margin-bottom: 28px;
}

.hero h1 {
    font-size: 42px;
    font-weight: 800;
    color: #164c35;
    margin-bottom: 8px;
}

.hero p {
    color: #527363;
    font-size: 16px;
}

.eyebrow {
    color: #26845b;
    font-weight: 700;
    font-size: 12px;
    letter-spacing: 2px;
    text-transform: uppercase;
}

.metric-card {
    background: rgba(255,255,255,0.60);
    border: 1px solid rgba(255,255,255,0.95);
    border-radius: 22px;
    padding: 22px;
    box-shadow: 0 8px 25px rgba(39,89,62,0.07);
    backdrop-filter: blur(20px);
    min-height: 125px;
}

.metric-label {
    color: #688477;
    font-size: 13px;
    font-weight: 600;
}

.metric-value {
    color: #164c35;
    font-size: 27px;
    font-weight: 800;
    margin-top: 8px;
}

.section-title {
    color: #174c36;
    font-size: 23px;
    font-weight: 800;
    margin-top: 12px;
    margin-bottom: 15px;
}

.small-muted {
    color: #6b8578;
    font-size: 13px;
}

.result-card {
    background: linear-gradient(
        135deg,
        rgba(221,249,231,0.85),
        rgba(255,255,255,0.75)
    );
    border: 1px solid rgba(255,255,255,0.95);
    border-radius: 25px;
    padding: 28px;
    box-shadow: 0 10px 35px rgba(39,89,62,0.10);
    backdrop-filter: blur(25px);
}

.stButton > button {
    background: linear-gradient(120deg, #176b4b, #27966a);
    color: white;
    border: 1px solid rgba(255,255,255,0.6);
    border-radius: 16px;
    padding: 13px 25px;
    font-weight: 700;
    box-shadow: 0 6px 18px rgba(23,107,75,0.20);
    transition: all 0.25s ease;
}

.stButton > button:hover {
    background: linear-gradient(120deg, #12583e, #1e8059);
    color: white;
    transform: translateY(-2px);
    box-shadow: 0 9px 24px rgba(23,107,75,0.28);
}

div[data-baseweb="input"] > div,
div[data-baseweb="select"] > div {
    background: rgba(255,255,255,0.65);
    border: 1px solid rgba(255,255,255,0.95);
    border-radius: 13px;
}

div[data-testid="stNumberInput"] label,
div[data-testid="stSelectbox"] label {
    color: #315c47;
    font-weight: 600;
}

hr {
    border-color: rgba(80,130,100,0.15);
}

footer {
    visibility: hidden;
}


/* ===== AIRGUARD LIQUID GLASS BACKGROUND ===== */

.stApp {
    background:
        linear-gradient(
            135deg,
            rgba(224, 245, 232, 0.62),
            rgba(226, 240, 250, 0.48)
        ),
        url("https://images.unsplash.com/photo-1457461027293-311fd5a4a6d6?auto=format&fit=crop&w=2400&q=85");

    background-size: cover;
    background-position: center;
    background-attachment: fixed;
    background-repeat: no-repeat;
}

/* Frosted glass panels */
.glass-card,
.metric-card,
.result-card,
.hero {
    background: rgba(255, 255, 255, 0.48) !important;
    backdrop-filter: blur(24px) saturate(160%);
    -webkit-backdrop-filter: blur(24px) saturate(160%);
    border: 1px solid rgba(255, 255, 255, 0.78);
    box-shadow:
        0 12px 40px rgba(20, 65, 45, 0.12),
        inset 0 1px 1px rgba(255, 255, 255, 0.75);
}

/* Glass sidebar */
[data-testid="stSidebar"] {
    background: rgba(238, 250, 241, 0.48) !important;
    backdrop-filter: blur(28px) saturate(160%);
    -webkit-backdrop-filter: blur(28px) saturate(160%);
    border-right: 1px solid rgba(255, 255, 255, 0.7);
}

/* Softer hero */
.hero {
    border-radius: 30px;
    padding: 40px;
}

/* Glass input fields */
div[data-baseweb="input"] > div,
div[data-baseweb="select"] > div {
    background: rgba(255, 255, 255, 0.65) !important;
    backdrop-filter: blur(15px);
    border: 1px solid rgba(255, 255, 255, 0.9);
    border-radius: 15px;
}

/* Smooth buttons */
.stButton > button {
    transition: all 0.3s ease;
    border-radius: 18px;
}

.stButton > button:hover {
    transform: translateY(-3px);
    box-shadow: 0 10px 28px rgba(23, 107, 75, 0.3);
}

</style>
""", unsafe_allow_html=True)

# ---------------------------------------------
# AQI INFORMATION
# ---------------------------------------------
aqi_info = {
    "Good": {
        "emoji": "🌿",
        "message": "Air quality is good. Enjoy outdoor activities!",
        "color": "#188653"
    },
    "Satisfactory": {
        "emoji": "🍃",
        "message": "Air quality is acceptable. Sensitive people should take care.",
        "color": "#68a64c"
    },
    "Moderate": {
        "emoji": "🌤️",
        "message": "Some people may experience breathing discomfort.",
        "color": "#c69a25"
    },
    "Poor": {
        "emoji": "🌫️",
        "message": "Reduce prolonged outdoor activities.",
        "color": "#d77b35"
    },
    "Very Poor": {
        "emoji": "⚠️",
        "message": "Avoid prolonged outdoor exposure. Take precautions.",
        "color": "#c94e4e"
    },
    "Severe": {
        "emoji": "🚨",
        "message": "Avoid outdoor activities and follow local health guidance.",
        "color": "#8d3434"
    }
}

# ---------------------------------------------
# SIDEBAR
# ---------------------------------------------
with st.sidebar:
    st.markdown("""
    <div style="text-align:center; padding:18px 5px;">
        <div style="font-size:48px;">🌿</div>
        <div style="font-size:25px;font-weight:800;color:#176b4b;">
            AirGuard AI
        </div>
        <div style="font-size:12px;color:#718b7b;">
            INTELLIGENT AIR MONITORING
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    page = st.radio(
        "NAVIGATION",
        ["🏠 Dashboard", "📖 AQI Guide", "🌱 About AirGuard"],
        label_visibility="visible"
    )

    st.markdown("---")

    st.markdown("""
    <div class="glass-card" style="padding:16px;">
        <div style="font-weight:700;color:#176b4b;">
            🌍 Breathe Better
        </div>
        <p class="small-muted">
            Understand your air quality and make informed decisions.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.caption("AirGuard AI · Eco Edition")

# ---------------------------------------------
# DASHBOARD
# ---------------------------------------------
if page == "🏠 Dashboard":

    st.markdown("""
    <div class="hero">
        <div class="eyebrow">SMART ENVIRONMENTAL INTELLIGENCE</div>
        <h1>Air Quality Dashboard 🌿</h1>
        <p>
            Discover the quality of the air around you.
            Enter pollutant measurements and let AI analyse the environment.
        </p>
    </div>
    """, unsafe_allow_html=True)

    # Top metrics
    m1, m2, m3 = st.columns(3)

    with m1:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-label">AI MODEL</div>
            <div class="metric-value">Random Forest</div>
            <div class="small-muted">Machine learning classifier</div>
        </div>
        """, unsafe_allow_html=True)

    with m2:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-label">POLLUTANTS ANALYSED</div>
            <div class="metric-value">06</div>
            <div class="small-muted">Environmental parameters</div>
        </div>
        """, unsafe_allow_html=True)

    with m3:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-label">MODEL TEST ACCURACY</div>
            <div class="metric-value">79.98%</div>
            <div class="small-muted">Held-out test dataset</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown('<div class="section-title">🧪 Enter Air Measurements</div>',
                unsafe_allow_html=True)

    st.markdown("""
    <p class="small-muted">
        Enter pollutant values in the appropriate units.
        The AI model will classify the air quality.
    </p>
    """, unsafe_allow_html=True)

    with st.container(border=True):
        c1, c2, c3 = st.columns(3)

        with c1:
            pm25 = st.number_input(
                "PM2.5 (µg/m³)", min_value=0.0,
                value=30.0, step=1.0
            )
            pm10 = st.number_input(
                "PM10 (µg/m³)", min_value=0.0,
                value=50.0, step=1.0
            )

        with c2:
            no2 = st.number_input(
                "NO2 (µg/m³)", min_value=0.0,
                value=20.0, step=1.0
            )
            so2 = st.number_input(
                "SO2 (µg/m³)", min_value=0.0,
                value=10.0, step=1.0
            )

        with c3:
            co = st.number_input(
                "CO (mg/m³)", min_value=0.0,
                value=1.0, step=0.1
            )
            o3 = st.number_input(
                "O3 (µg/m³)", min_value=0.0,
                value=30.0, step=1.0
            )

    st.markdown("<br>", unsafe_allow_html=True)

    predict_button = st.button(
        "✨ Analyse Air Quality",
        use_container_width=True
    )

    if predict_button:

        input_data = pd.DataFrame(
            [[pm25, pm10, no2, so2, co, o3]],
            columns=["PM2.5", "PM10", "NO2", "SO2", "CO", "O3"]
        )

        prediction = model.predict(input_data)[0]

        probabilities = model.predict_proba(input_data)[0]
        classes = model.classes_

        confidence = float(np.max(probabilities)) * 100

        info = aqi_info.get(
            str(prediction),
            {
                "emoji": "🌍",
                "message": "Prediction completed.",
                "color": "#176b4b"
            }
        )

        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown('<div class="section-title">🌍 AI Analysis Results</div>',
                    unsafe_allow_html=True)

        st.markdown(f"""
        <div class="result-card">
            <div class="eyebrow">PREDICTED AIR QUALITY CATEGORY</div>
            <div style="font-size:44px;font-weight:800;color:{info['color']};
                        margin:12px 0;">
                {info['emoji']} {prediction}
            </div>
            <div style="font-size:16px;color:#527363;">
                {info['message']}
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        r1, r2 = st.columns(2)

        with r1:
            st.markdown("""
            <div class="metric-card">
                <div class="metric-label">PREDICTION CONFIDENCE</div>
            </div>
            """, unsafe_allow_html=True)

            st.metric("Model confidence", f"{confidence:.2f}%")
            st.progress(confidence / 100)

        with r2:
            st.markdown("""
            <div class="metric-card">
                <div class="metric-label">POLLUTANTS ANALYSED</div>
                <div class="metric-value">6 / 6</div>
                <div class="small-muted">All input parameters processed</div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown('<div class="section-title">📊 Pollutant Measurements</div>',
                    unsafe_allow_html=True)

        pollutant_df = pd.DataFrame({
            "Pollutant": ["PM2.5", "PM10", "NO2", "SO2", "CO", "O3"],
            "Value": [pm25, pm10, no2, so2, co, o3]
        })

        fig = px.bar(
            pollutant_df,
            x="Pollutant",
            y="Value",
            color="Value",
            color_continuous_scale=["#b8e7cb", "#4ba77a", "#176b4b"],
            template="plotly_white"
        )

        fig.update_layout(
            paper_bgcolor="rgba(255,255,255,0)",
            plot_bgcolor="rgba(255,255,255,0.35)",
            font_color="#315c47",
            showlegend=False,
            margin=dict(l=10, r=10, t=20, b=10)
        )

        st.plotly_chart(fig, use_container_width=True)

        st.markdown('<div class="section-title">🎯 Class Probabilities</div>',
                    unsafe_allow_html=True)

        probability_df = pd.DataFrame({
            "Category": classes,
            "Probability": probabilities * 100
        }).sort_values("Probability", ascending=True)

        fig2 = px.bar(
            probability_df,
            x="Probability",
            y="Category",
            orientation="h",
            color="Probability",
            color_continuous_scale=["#b8e7cb", "#4ba77a", "#176b4b"],
            template="plotly_white"
        )

        fig2.update_layout(
            paper_bgcolor="rgba(255,255,255,0)",
            plot_bgcolor="rgba(255,255,255,0.35)",
            font_color="#315c47",
            showlegend=False,
            margin=dict(l=10, r=10, t=20, b=10),
            xaxis_title="Probability (%)",
            yaxis_title=""
        )

        st.plotly_chart(fig2, use_container_width=True)

        csv = input_data.copy()
        csv["Predicted AQI Category"] = str(prediction)
        csv["Confidence (%)"] = round(confidence, 2)

        st.download_button(
            "⬇️ Download Analysis Report",
            csv.to_csv(index=False).encode("utf-8"),
            file_name="AirGuard_AI_Report.csv",
            mime="text/csv",
            use_container_width=True
        )

    else:
        st.markdown("""
        <div class="glass-card" style="text-align:center;padding:35px;">
            <div style="font-size:42px;">🍃</div>
            <h3 style="color:#176b4b;">Ready to analyse your air?</h3>
            <p class="small-muted">
                Enter the six pollutant measurements above and press
                Analyse Air Quality to get your AI prediction.
            </p>
        </div>
        """, unsafe_allow_html=True)

# ---------------------------------------------
# AQI GUIDE
# ---------------------------------------------
elif page == "📖 AQI Guide":

    st.markdown("""
    <div class="hero">
        <div class="eyebrow">UNDERSTANDING AIR QUALITY</div>
        <h1>Air Quality Guide 🌍</h1>
        <p>
            Learn what each predicted air quality category means
            and how you can respond.
        </p>
    </div>
    """, unsafe_allow_html=True)

    for category, info in aqi_info.items():
        st.markdown(f"""
        <div class="glass-card">
            <div style="font-size:23px;font-weight:800;color:{info['color']};">
                {info['emoji']} {category}
            </div>
            <p style="color:#527363;margin-bottom:0;">
                {info['message']}
            </p>
        </div>
        """, unsafe_allow_html=True)

    st.caption(
        "These are general educational suggestions, not personalised medical advice."
    )

# ---------------------------------------------
# ABOUT PAGE
# ---------------------------------------------
elif page == "🌱 About AirGuard":

    st.markdown("""
    <div class="hero">
        <div class="eyebrow">ABOUT THE PROJECT</div>
        <h1>Meet AirGuard AI 🌿</h1>
        <p>
            An AI-powered environmental classification project
            designed to make air quality information easier to understand.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="glass-card">
        <h3 style="color:#176b4b;">🎯 Project Objective</h3>
        <p>
            AirGuard AI uses machine learning to classify air quality
            based on six pollutant measurements.
        </p>
    </div>

    <div class="glass-card">
        <h3 style="color:#176b4b;">🤖 Machine Learning Model</h3>
        <p>
            Random Forest Classifier with median imputation.
            The trained model is loaded from the existing
            airguard_model.joblib file.
        </p>
    </div>

    <div class="glass-card">
        <h3 style="color:#176b4b;">🧪 Input Parameters</h3>
        <p>
            PM2.5 · PM10 · NO2 · SO2 · CO · O3
        </p>
    </div>

    <div class="glass-card">
        <h3 style="color:#176b4b;">📊 Model Performance</h3>
        <p>
            Held-out test accuracy: <b>79.98%</b>
        </p>
        <p class="small-muted">
            This is the accuracy measured during the model's original
            test evaluation, not a guarantee of future predictions.
        </p>
    </div>

    <div class="glass-card">
        <h3 style="color:#176b4b;">⚙️ Technology Stack</h3>
        <p>
            Python · Streamlit · Pandas · NumPy · Scikit-learn · Plotly
        </p>
    </div>

    <div class="glass-card">
        <h3 style="color:#176b4b;">🌍 Our Vision</h3>
        <p>
            To encourage environmental awareness through accessible
            artificial intelligence and data-driven insights.
        </p>
    </div>
    """, unsafe_allow_html=True)

# ---------------------------------------------
# FOOTER
# ---------------------------------------------
st.markdown("---")

st.markdown("""
<div style="text-align:center;padding:15px;color:#6c8978;">
    <div style="font-size:22px;">🌿</div>
    <b style="color:#176b4b;">AirGuard AI</b>
    <div style="font-size:12px;margin-top:5px;">
        Smarter Insights · Cleaner Tomorrow
    </div>
    <div style="font-size:11px;margin-top:8px;">
        AI-based educational air quality classification project
    </div>
</div>
""", unsafe_allow_html=True)

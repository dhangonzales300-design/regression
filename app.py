import streamlit as st
import joblib
import numpy as np
import os

# --- To run this app ---
# Open Terminal (Ctrl + `) and type: streamlit run app.py
# -----------------------

st.set_page_config(
    page_title="TalentComp · Salary Optimizer",
    page_icon="💼",
    layout="centered"
)

# ── Custom CSS ──────────────────────────────────────────────────────────────
st.markdown("""
<link href="https://fonts.googleapis.com/css2?family=DM+Serif+Display&family=DM+Sans:wght@300;400;500;600&display=swap" rel="stylesheet">

<style>
/* ── Root palette ── */
:root {
    --navy:    #0a0f1d;
    --navy-mid:#111827;
    --slate:   #1f2937;
    --gold:    #d4af37;
    --gold-lt: #f3e5ab;
    --teal:    #0d9488;
    --text:    #f3f4f6;
    --muted:   #9ca3af;
    --border:  rgba(255, 255, 255, 0.08);
    --glass:   rgba(17, 24, 39, 0.95);
    --offer-bg: #111e2e;
    --offer-border: #3b82f6;
}

/* ── Base Setup ── */
.stApp {
    background-color: var(--navy);
    color: var(--text);
    font-family: 'DM Sans', sans-serif;
}

/* ── Typography ── */
h1, h2, h3 {
    font-family: 'DM Serif Display', serif;
    color: var(--text);
    font-weight: 400;
}
.header-title {
    font-size: 2.8rem;
    margin-bottom: 0.2rem;
    color: var(--text);
}
.header-sub {
    font-size: 1.1rem;
    color: var(--muted);
    margin-bottom: 2.5rem;
}

/* ── Form Inputs ── */
.stNumberInput > div > div > input,
.stSlider > div {
    background-color: rgba(0,0,0,0.2) !important;
    border-radius: 6px !important;
}

/* ── Buttons ── */
.stButton > button {
    width: 100%;
    background: linear-gradient(135deg, #1e293b, #0f172a);
    color: #fff !important;
    border: 1px solid var(--border) !important;
    padding: 0.85rem 0;
    border-radius: 8px;
    font-family: 'DM Sans', sans-serif;
    font-weight: 600;
    letter-spacing: 0.5px;
    transition: all 0.3s ease;
    margin-top: 1rem;
}
.stButton > button:hover {
    background: linear-gradient(135deg, var(--teal), #14b8a6);
    border-color: #5eead4 !important;
    box-shadow: 0 4px 15px rgba(13, 148, 136, 0.3);
    transform: translateY(-2px);
}

/* ── Offer Card ── */
.offer-card {
    background: var(--offer-bg);
    border: 1px solid var(--offer-border);
    border-radius: 12px;
    padding: 2.2rem;
    margin-top: 2rem;
    text-align: center;
    box-shadow: 0 10px 30px rgba(59, 130, 246, 0.15);
    animation: slideUp 0.6s cubic-bezier(0.16, 1, 0.3, 1) forwards;
}
.offer-label {
    font-size: 0.9rem;
    text-transform: uppercase;
    letter-spacing: 2px;
    color: var(--muted);
    margin-bottom: 0.5rem;
}
.offer-salary {
    font-family: 'DM Serif Display', serif;
    font-size: 3.5rem;
    color: #60a5fa;
    margin-bottom: 0.25rem;
}
.offer-annual {
    font-size: 1.12rem;
    color: #93c5fd;
    margin-bottom: 1.5rem;
}

/* ── Benchmark Gauge ── */
.market-gauge-container {
    background: rgba(0, 0, 0, 0.2);
    border-radius: 8px;
    padding: 1rem;
    margin: 1rem 0;
}
.gauge-label {
    display: flex;
    justify-content: space-between;
    font-size: 0.85rem;
    color: var(--muted);
    margin-bottom: 0.4rem;
}
.gauge-bar-outer {
    background: #1f2937;
    border-radius: 10px;
    height: 10px;
    width: 100%;
    overflow: hidden;
    position: relative;
}
.gauge-bar-inner {
    background: linear-gradient(90deg, #60a5fa, #34d399);
    height: 100%;
    border-radius: 10px;
}

.offer-details {
    display: flex;
    justify-content: space-around;
    border-top: 1px solid rgba(255, 255, 255, 0.08);
    padding-top: 1.25rem;
    margin-top: 1.25rem;
}
.detail-item {
    text-align: center;
}
.detail-val {
    font-weight: 600;
    color: var(--text);
    font-size: 1.15rem;
}
.detail-lbl {
    font-size: 0.8rem;
    color: var(--muted);
}

/* ── Footer ── */
.footer {
    text-align: center;
    color: var(--muted);
    font-size: 0.85rem;
    margin-top: 4rem;
    padding-top: 1rem;
    border-top: 1px solid var(--border);
}

@keyframes slideUp {
    from { opacity: 0; transform: translateY(15px); }
    to { opacity: 1; transform: translateY(0); }
}
</style>
""", unsafe_allow_html=True)

# ── Load Model ───────────────────────────────────────────────────────────────
@st.cache_resource
def load_model():
    model_path = 'tech_talent_salary_model.pkl'
    if os.path.exists(model_path):
        return joblib.load(model_path)
    return None

model = load_model()

# ── Header ───────────────────────────────────────────────────────────────────
st.markdown("""
    <div class="header-title">TalentComp Engine</div>
    <div class="header-sub">Corporate Salary & Baseline Offer Strategy System</div>
""", unsafe_allow_html=True)

if model is None:
    st.error("Model file 'tech_talent_salary_model.pkl' not found. Please ensure it is in the same directory as app.py.")
    st.stop()

# ── Form ─────────────────────────────────────────────────────────────────────
st.markdown("<h3 style='font-size: 1.4rem; margin-bottom: 1rem;'>Candidate Experience & Performance Profile</h3>", unsafe_allow_html=True)

col1, col2 = st.columns(2, gap="large")

with col1:
    years_exp = st.slider("Years of Experience", min_value=0, max_value=20, value=5, help="Total professional industry experience in years.")
    skills_count = st.slider("Core Skills Count", min_value=1, max_value=15, value=6, help="Total verified framework, pipeline, or language competencies.")
    remote_ratio = st.slider(
        "Remote Preference Ratio", 
        min_value=0.0, 
        max_value=1.0, 
        value=0.5, 
        step=0.1, 
        help="0.0 = Fully Onsite, 1.0 = Fully Remote flexibility request."
    )

with col2:
    interview_score = st.number_input("Technical Interview Score", min_value=1, max_value=100, value=75, help="Scored live algorithm, architectural, and systems screening evaluation.")
    certs_held = st.number_input("Certifications Held", min_value=0, max_value=10, value=2, help="Count of verified professional cloud, DevOps, or specialization certifications.")

# ── Prediction Logic ─────────────────────────────────────────────────────────
if st.button("Generate Compensation Valuation"):
    # Features must match the exact order trained in the notebook:
    # Years_of_Experience, Core_Skills_Count, Technical_Interview_Score, Certifications_Held, Remote_Preference_Ratio
    input_data = np.array([[
        years_exp, skills_count, interview_score, certs_held, remote_ratio
    ]])
    
    predicted_salary = model.predict(input_data)[0]
    annual_salary = predicted_salary * 12

    st.markdown("### Recommended Baseline Salary")
    st.metric(label="Monthly Salary", value=f"${predicted_salary:,.2f}", delta=f"${annual_salary:,.2f} / yr")

    details_col1, details_col2, details_col3, details_col4 = st.columns(4)
    details_col1.metric("Experience", f"{years_exp} yrs")
    details_col2.metric("Core Tech Stack", f"{skills_count}")
    details_col3.metric("Tech Interview", f"{interview_score}/100")
    details_col4.metric("Remote Flex", f"{remote_ratio * 100:.0f}%")
    st.balloons()

# ── Footer ───────────────────────────────────────────────────────────────────
st.markdown("""
<div class="footer">
    Powered by Random Forest Regressor &nbsp;·&nbsp; HR Decision Support System &nbsp;·&nbsp; Keep Confidential
</div>
""", unsafe_allow_html=True)
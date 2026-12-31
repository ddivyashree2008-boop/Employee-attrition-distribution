import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# --- 1. PAGE CONFIGURATION ---
st.set_page_config(
    page_title="Employee Attrition Predictor",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- 2. CORAL & SLATE CUSTOM CSS THEME ---
st.markdown("""
<style>
    /* Main Background: Warm Cream */
    .stApp {
        background-color: #FAF8F5;
        color: #1E242B;
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    }

    /* Sidebar: Dark Slate */
    [data-testid="stSidebar"] {
        background-color: #2B303A;
        color: #F4F5F7;
    }
    [data-testid="stSidebar"] h1, 
    [data-testid="stSidebar"] h2, 
    [data-testid="stSidebar"] h3, 
    [data-testid="stSidebar"] label, 
    [data-testid="stSidebar"] p,
    [data-testid="stSidebar"] .stMarkdown {
        color: #F4F5F7 !important;
    }

    /* Sidebar Inputs */
    [data-testid="stSidebar"] .stSelectbox div[data-baseweb="select"] > div,
    [data-testid="stSidebar"] .stNumberInput input {
        background-color: #383F4C;
        color: #FFFFFF;
        border: 1px solid #4B5465;
        border-radius: 8px;
    }

    /* Buttons: Coral */
    .stButton > button {
        background-color: #FF6B5B;
        color: #FFFFFF !important;
        border: none;
        border-radius: 8px;
        padding: 0.65rem 1.5rem;
        font-weight: 600;
        letter-spacing: 0.3px;
        transition: all 0.25s ease;
        width: 100%;
        box-shadow: 0 4px 10px rgba(255, 107, 91, 0.25);
    }
    .stButton > button:hover {
        background-color: #E85A4A;
        transform: translateY(-1px);
        box-shadow: 0 6px 14px rgba(255, 107, 91, 0.35);
    }

    /* Cards: White with Soft Shadow */
    .theme-card {
        background-color: #FFFFFF;
        padding: 1.5rem;
        border-radius: 14px;
        border: 1px solid #EFECE6;
        box-shadow: 0 4px 16px rgba(43, 48, 58, 0.04);
        margin-bottom: 1.2rem;
    }

    /* Highlights: Soft Orange */
    .highlight-banner {
        background-color: #FFF1E6;
        border-left: 5px solid #FF9F68;
        padding: 1rem 1.25rem;
        border-radius: 8px;
        color: #2B303A;
        margin-bottom: 1.5rem;
    }
    .highlight-badge {
        background-color: #FF9F68;
        color: #FFFFFF;
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 0.85rem;
        font-weight: 600;
        display: inline-block;
    }

    /* Metric Styling */
    .metric-label {
        font-size: 0.88rem;
        color: #646E7A;
        font-weight: 500;
        margin-bottom: 4px;
    }
    .metric-value {
        font-size: 1.85rem;
        font-weight: 700;
        color: #2B303A;
    }
    .metric-accent {
        color: #FF6B5B;
    }
</style>
""", unsafe_allow_html=True)

# --- 3. SIDEBAR: EMPLOYEE INPUTS ---
with st.sidebar:
    st.markdown("## 🧑‍💼 Employee Profile")
    st.markdown("Configure employee attributes to evaluate retention risk.")
    st.markdown("---")

    age = st.slider("Age", 18, 65, 32)
    department = st.selectbox("Department", ["Sales", "Research & Development", "Human Resources"])
    monthly_income = st.number_input("Monthly Income ($)", min_value=1000, max_value=25000, value=5500, step=250)
    years_at_company = st.slider("Years at Company", 0, 40, 4)
    job_satisfaction = st.select_slider("Job Satisfaction (1-4)", options=[1, 2, 3, 4], value=3)
    work_life_balance = st.select_slider("Work-Life Balance (1-4)", options=[1, 2, 3, 4], value=3)
    overtime = st.radio("Works Overtime?", ["No", "Yes"], horizontal=True)

    st.markdown("---")
    predict_btn = st.button("Predict Attrition Risk")

# --- 4. PREDICTION LOGIC (Replace with your trained ML model) ---
def calculate_attrition_risk(age, dept, income, years, sat, wlb, ot):
    # Heuristic scoring formula (swap with model.predict_proba() when connecting .pkl)
    score = 0.25
    if ot == "Yes":
        score += 0.28
    if sat <= 2:
        score += 0.18
    if wlb <= 2:
        score += 0.12
    if income < 4000:
        score += 0.14
    if years < 2:
        score += 0.10
    if age < 28:
        score += 0.08
    if dept == "Sales":
        score += 0.05
    return min(max(score, 0.04), 0.96)

risk_prob = calculate_attrition_risk(
    age, department, monthly_income, years_at_company, job_satisfaction, work_life_balance, overtime
)
risk_pct = round(risk_prob * 100, 1)
is_high_risk = risk_pct >= 50.0

# --- 5. MAIN DASHBOARD LAYOUT ---
st.markdown("# Employee Attrition Prediction")
st.markdown(
    '<div class="highlight-banner">'
    '<strong>HR Analytics Workspace:</strong> Adjust employee parameters in the Slate sidebar and click '
    '<strong>Predict Attrition Risk</strong> to evaluate turnover probability and key retention drivers.'
    '</div>',
    unsafe_allow_html=True
)

# Top KPI Cards Row
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown(f"""
    <div class="theme-card">
        <div class="metric-label">Attrition Probability</div>
        <div class="metric-value metric-accent">{risk_pct}%</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    status_text = "High Risk" if is_high_risk else "Low Risk"
    st.markdown(f"""
    <div class="theme-card">
        <div class="metric-label">Risk Classification</div>
        <div class="metric-value">{status_text}</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class="theme-card">
        <div class="metric-label">Monthly Compensation</div>
        <div class="metric-value">${monthly_income:,}</div>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown(f"""
    <div class="theme-card">
        <div class="metric-label">Company Tenure</div>
        <div class="metric-value">{years_at_company} yrs</div>
    </div>
    """, unsafe_allow_html=True)

# Middle Section: Prediction Summary & Feature Drivers
left_col, right_col = st.columns([1, 1.35])

with left_col:
    st.markdown('<div class="theme-card">', unsafe_allow_html=True)
    st.subheader("Retention Assessment")
    st.markdown(f'<span class="highlight-badge">{department}</span>', unsafe_allow_html=True)
    st.markdown("<br><br>", unsafe_allow_html=True)

    if is_high_risk:
        st.error(f"**Elevated Turnover Alert ({risk_pct}%):** Immediate retention review recommended.")
        st.markdown("""
        **Recommended HR Actions:**
        * Review overtime workload and schedule flexibility.
        * Conduct a 1-on-1 career growth & compensation check-in.
        * Evaluate role satisfaction and team alignment.
        """)
    else:
        st.success(f"**Stable Retention Outlook ({risk_pct}%):** Employee shows strong retention indicators.")
        st.markdown("""
        **Recommended HR Actions:**
        * Maintain regular quarterly feedback loops.
        * Continue current work-life balance support.
        * Consider for peer mentorship or skill-growth programs.
        """)
    st.markdown('</div>', unsafe_allow_html=True)

with right_col:
    st.markdown('<div class="theme-card">', unsafe_allow_html=True)
    st.subheader("Key Attrition Risk Drivers")

    drivers_df = pd.DataFrame({
        "Factor": ["Overtime Impact", "Compensation Gap", "Job Dissatisfaction", "Work-Life Strain", "Early Tenure"],
        "Risk Contribution (%)": [
            28 if overtime == "Yes" else 5,
            18 if monthly_income < 4500 else 6,
            (5 - job_satisfaction) * 6,
            (5 - work_life_balance) * 5,
            14 if years_at_company < 3 else 4
        ]
    }).sort_values("Risk Contribution (%)", ascending=True)

    fig = px.bar(
        drivers_df,
        x="Risk Contribution (%)",
        y="Factor",
        orientation="h",
        color_discrete_sequence=["#FF6B5B"]
    )
    fig.update_layout(
        plot_bgcolor="#FFFFFF",
        paper_bgcolor="#FFFFFF",
        font=dict(color="#2B303A"),
        margin=dict(l=10, r=10, t=10, b=10),
        height=270,
        xaxis=dict(gridcolor="#EFECE6"),
        yaxis=dict(title="")
    )
    st.plotly_chart(fig, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

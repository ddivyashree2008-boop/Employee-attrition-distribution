
import streamlit as st
import pandas as pd

# --- 1. PAGE CONFIGURATION ---
st.set_page_config(
    page_title="Employee Attrition Prediction",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- 2. SESSION STATE FOR NAVIGATION ---
if "page" not in st.session_state:
    st.session_state.page = "Home"


def go_to_page(page_name):
    st.session_state.page = page_name


# --- 3. CORAL & SLATE CUSTOM CSS THEME ---
st.markdown("""
<style>
    .stApp {
        background-color: #FAF8F5;
        color: #1E242B;
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    }

    [data-testid="stSidebar"] {
        background-color: #2B303A;
        color: #F4F5F7;
    }

    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3,
    [data-testid="stSidebar"] p,
    [data-testid="stSidebar"] label,
    [data-testid="stSidebar"] span {
        color: #F4F5F7 !important;
    }

    [data-testid="stSidebar"] .stButton > button {
        background-color: #383F4C;
        color: #F4F5F7 !important;
        border: 1px solid #4B5465;
        border-radius: 8px;
        text-align: left;
        padding: 0.65rem 1rem;
        font-weight: 600;
        width: 100%;
        margin-bottom: 0.4rem;
        box-shadow: none;
    }

    [data-testid="stSidebar"] .stButton > button:hover {
        background-color: #FF6B5B;
        border-color: #FF6B5B;
        color: #FFFFFF !important;
    }

    .eyebrow-label {
        color: #FF6B5B;
        font-size: 0.78rem;
        font-weight: 700;
        letter-spacing: 1.2px;
        text-transform: uppercase;
        margin-bottom: 0.25rem;
    }

    .main-title {
        color: #1E242B;
        font-size: 2.1rem;
        font-weight: 700;
        margin-top: 0;
        margin-bottom: 0.25rem;
    }

    .main-subtitle {
        color: #64748B;
        font-size: 0.98rem;
        margin-bottom: 1.75rem;
    }

    .theme-card {
        background-color: #FFFFFF;
        padding: 1.65rem;
        border-radius: 14px;
        border: 1px solid #EFECE6;
        box-shadow: 0 4px 18px rgba(43, 48, 58, 0.04);
        margin-bottom: 1.25rem;
    }

    [data-testid="stForm"] {
        background-color: #FFFFFF;
        padding: 2rem 2.25rem;
        border-radius: 14px;
        border: 1px solid #EFECE6;
        box-shadow: 0 4px 20px rgba(43, 48, 58, 0.04);
    }

    .highlight-banner {
        background-color: #FFF1E6;
        border-left: 5px solid #FF9F68;
        padding: 1.15rem 1.4rem;
        border-radius: 10px;
        color: #2B303A;
        margin-bottom: 1.5rem;
    }

    .highlight-badge {
        background-color: #FF9F68;
        color: #FFFFFF;
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 0.8rem;
        font-weight: 600;
        display: inline-block;
        margin-bottom: 0.5rem;
    }

    .section-title {
        color: #1E242B;
        font-size: 1.08rem;
        font-weight: 600;
        margin-bottom: 0.1rem;
    }

    .section-desc {
        color: #94A3B8;
        font-size: 0.86rem;
        margin-bottom: 1.1rem;
    }

    .stSelectbox label,
    .stNumberInput label {
        color: #334155 !important;
        font-weight: 600 !important;
        font-size: 0.85rem !important;
    }

    .stButton > button,
    [data-testid="stFormSubmitButton"] > button {
        background-color: #FF6B5B;
        color: #FFFFFF !important;
        border: none;
        border-radius: 8px;
        padding: 0.65rem 1.4rem;
        font-weight: 600;
        font-size: 0.92rem;
        box-shadow: 0 4px 12px rgba(255, 107, 91, 0.25);
        transition: all 0.2s ease;
        width: 100%;
    }

    .stButton > button:hover,
    [data-testid="stFormSubmitButton"] > button:hover {
        background-color: #E85A4A;
        transform: translateY(-1px);
    }

    .result-card {
        background-color: #FFF1E6;
        border-left: 5px solid #FF9F68;
        padding: 1.35rem 1.6rem;
        border-radius: 10px;
        margin-top: 1.25rem;
        color: #1E242B;
    }
</style>
""", unsafe_allow_html=True)


# --- 4. SIDEBAR NAVIGATION ---
with st.sidebar:
    st.markdown("## 📊 Attrition AI")
    st.markdown("HR Retention Analytics")
    st.markdown("---")

    if st.button("🏠  Home"):
        go_to_page("Home")

    if st.button("🎯  Prediction"):
        go_to_page("Prediction")

    st.markdown("---")
    st.markdown(f"**Active Page:** `{st.session_state.page}`")
    st.caption("Coral & Slate Theme • ML Workspace")


# --- 5. PAGE 1: HOME ---
if st.session_state.page == "Home":

    st.markdown(
        '<div class="eyebrow-label">HR ANALYTICS & MACHINE LEARNING</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<h1 class="main-title">Employee Attrition Prediction</h1>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<p class="main-subtitle">Proactively identify employee turnover risks and improve workforce retention using predictive analytics.</p>',
        unsafe_allow_html=True
    )

    st.markdown("""
    <div class="highlight-banner">
        <strong>Welcome to the Retention Intelligence Portal:</strong>
        Evaluate employee turnover likelihood using demographic,
        compensation, and tenure indicators in seconds.
    </div>
    """, unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown("""
        <div class="theme-card">
            <span class="highlight-badge">Input Features</span>
            <h3 style="margin: 0.3rem 0; color: #2B303A;">8 Core Attributes</h3>
            <p style="color: #64748B; font-size: 0.9rem; margin: 0;">
                Combines personal background and employment history metrics.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="theme-card">
            <span class="highlight-badge">Instant Scoring</span>
            <h3 style="margin: 0.3rem 0; color: #2B303A;">Real-Time Risk</h3>
            <p style="color: #64748B; font-size: 0.9rem; margin: 0;">
                Generates immediate attrition probability and retention insights.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown("""
        <div class="theme-card">
            <span class="highlight-badge">Decision Support</span>
            <h3 style="margin: 0.3rem 0; color: #2B303A;">Actionable HR</h3>
            <p style="color: #64748B; font-size: 0.9rem; margin: 0;">
                Helps HR teams prioritize check-ins and compensation reviews.
            </p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("""
    <div class="theme-card">
        <h3 style="margin-top: 0; color: #2B303A;">
            How the Prediction Model Works
        </h3>
        <p style="color: #475569; font-size: 0.95rem; line-height: 1.6;">
            Our classification pipeline evaluates key workforce patterns across
            <strong>Education, Age, Gender, City, Joining Year, Payment Tier,
            Domain Experience,</strong> and <strong>Bench History</strong>
            to estimate whether an employee is likely to stay or leave.
        </p>
    </div>
    """, unsafe_allow_html=True)

    btn_col, _ = st.columns([1.2, 2.8])

    with btn_col:
        if st.button("Start Attrition Prediction →"):
            go_to_page("Prediction")
            st.rerun()


# --- 6. PAGE 2: PREDICTION ---
elif st.session_state.page == "Prediction":

    st.markdown(
        '<div class="eyebrow-label">MACHINE LEARNING</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<h1 class="main-title">Employee Attrition Prediction</h1>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<p class="main-subtitle">Enter employee details to predict the possibility of attrition.</p>',
        unsafe_allow_html=True
    )

    with st.form("attrition_form"):

        st.markdown(
            '<div class="section-title">Personal Information</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            '<div class="section-desc">Provide basic employee details.</div>',
            unsafe_allow_html=True
        )

        col1, col2 = st.columns(2)

        with col1:
            education = st.selectbox(
                "Education",
                ["Select education", "Bachelors", "Masters", "PHD"],
                index=0
            )

            gender = st.selectbox(
                "Gender",
                ["Select gender", "Male", "Female"],
                index=0
            )

        with col2:
            age = st.number_input(
                "Age",
                min_value=18,
                max_value=65,
                value=None,
                placeholder="Enter age"
            )

            city = st.selectbox(
                "City",
                ["Select city", "Bangalore", "Pune", "New Delhi"],
                index=0
            )

        st.markdown(
            "<hr style='border: none; border-top: 1px solid #F1F5F9; margin: 1.5rem 0;'>",
            unsafe_allow_html=True
        )

        st.markdown(
            '<div class="section-title">Employment Information</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            '<div class="section-desc">Provide the employee\'s work-related details.</div>',
            unsafe_allow_html=True
        )

        col3, col4 = st.columns(2)

        with col3:
            joining_year = st.number_input(
                "Joining Year",
                min_value=2000,
                max_value=2026,
                value=None,
                step=1,
                placeholder="Example: 2018"
            )

            experience = st.number_input(
                "Experience in Current Domain",
                min_value=0,
                max_value=40,
                value=None,
                step=1,
                placeholder="Years of experience"
            )

        with col4:
            payment_tier = st.selectbox(
                "Payment Tier",
                [
                    "Select payment tier",
                    "Tier 1 (Highest)",
                    "Tier 2 (Mid)",
                    "Tier 3 (Entry)"
                ],
                index=0
            )

            ever_benched = st.selectbox(
                "Ever Benched?",
                ["Select an option", "No", "Yes"],
                index=0
            )

        st.write("")

        spacer, cancel_col, submit_col = st.columns([2.4, 1, 1.3])

        with cancel_col:
            cancel_clicked = st.form_submit_button("Cancel")

        with submit_col:
            predict_clicked = st.form_submit_button("Predict Attrition →")

    if cancel_clicked:
        go_to_page("Home")
        st.rerun()

    if predict_clicked:

        if (
            education == "Select education"
            or gender == "Select gender"
            or city == "Select city"
            or payment_tier == "Select payment tier"
            or ever_benched == "Select an option"
            or age is None
            or joining_year is None
            or experience is None
        ):
            st.warning(
                "Please complete all Personal and Employment Information fields before predicting."
            )

        else:
            risk_score = 0.22

            if payment_tier == "Tier 3 (Entry)":
                risk_score += 0.25

            if ever_benched == "Yes":
                risk_score += 0.22

            if joining_year >= 2018:
                risk_score += 0.16

            if gender == "Female":
                risk_score += 0.08

            if city == "Pune":
                risk_score += 0.10

            probability = min(round(risk_score * 100, 1), 95.0)

            prediction_label = (
                "High Attrition Risk (Likely to Leave)"
                if probability >= 50
                else "Low Attrition Risk (Likely to Stay)"
            )

            st.markdown(f"""
            <div class="result-card">
                <h3>Prediction Result</h3>
                <h2>{prediction_label}</h2>
                <p>Estimated Attrition Probability: <strong>{probability}%</strong></p>
            </div>
            """, unsafe_allow_html=True)

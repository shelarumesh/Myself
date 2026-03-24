import streamlit as st

# --- PAGE CONFIG ---
st.set_page_config(page_title="Umesh Shelar | Data Science Portfolio", page_icon="📊", layout="wide")

# --- CUSTOM CSS FOR STYLING ---
st.markdown("""
    <style>
    .main {
        background-color: #f8f9fa;
    }
    .stHeader {
        color: #1f77b4;
    }
    .skill-tag {
        background-color: #e1f5fe;
        border: 1px solid #01579b;
        border-radius: 5px;
        padding: 5px 10px;
        margin: 5px;
        display: inline-block;
        font-weight: bold;
    }
    </style>
    """, unsafe_allow_html=True)

# --- SIDEBAR ---
with st.sidebar:
    st.title("Umesh Shelar")
    st.info("📍 Pune, Maharashtra")
    st.write("📞 +91 7057279787")
    st.write("📧 shelarumesh1006@gmail.com")
    st.markdown("[🔗 LinkedIn](https://linkedin.com/in/umesh-shelar)")
    st.markdown("[💻 GitHub](https://github.com/shelarumesh1006)")
    st.markdown("---")
    st.write("🏆 **Key Highlights**")
    st.write("- 5+ Years Experience")
    st.write("- Senior Data Analyst")
    st.write("- ML & Power BI Expert")

# --- HEADER SECTION ---
col1, col2 = st.columns([2, 1])
with col1:
    st.title("Senior Analyst & Data Scientist")
    st.subheader("Specializing in ML, Power BI, and Data Engineering")
    st.write("""
    Seeking to apply deep technical knowledge in Python, Machine Learning, and Power BI 
    to drive data-driven decision making and business growth.
    """)

# --- SUMMARY METRICS ---
st.markdown("---")
m1, m2, m3, m4 = st.columns(4)
m1.metric("Experience", "5+ Years")
m2.metric("Major Projects", "10+")
m3.metric("ML Models", "15+")
m4.metric("Dashboards", "20+")

# --- EXPERIENCE SECTION ---
st.header("💼 Professional Experience")

# Current Role
with st.container():
    st.subheader("Sr. Analyst | DENTSU Global / Merkle Inspire")
    st.caption("April 2025 - Present")
    st.write("""
    - **Dashboarding:** Design and monitor Power BI dashboards, managing pipelines for complex datasets (Google Ads, Meta, TikTok).
    - **ML Implementation:** Built clustering algorithms for customer behavior analysis and churn prediction (LTV & Future Value).
    - **Automation:** Developed Python scripts for automated data extraction from Snowflake, GCP, and Bing Ads, saving manual hours.
    """)

# Ugam Role
with st.container():
    st.subheader("Sr. Analyst | Ugam Solution (Dentsu)")
    st.caption("July 2024 - March 2025")
    st.write("""
    - **Modeling:** Implemented and evaluated ML algorithms like Logistic Regression, XGBoost, and Random Forest.
    - **KPI Tracking:** Analyzed complex marketing metrics (CTR, CPC, ROAS, ROI) using GCP BigQuery and Tableau.
    """)

# Delta India Role
with st.container():
    st.subheader("Data Scientist | Delta India Pvt. Ltd.")
    st.caption("May 2020 - July 2024")
    st.write("""
    - **Leadership:** Directed a team of 10 data scientists using Agile methodologies, improving delivery speed by 20%.
    - **Impact:** Statistical analysis led to a 5% increase in product sales and 15% improvement in customer satisfaction.
    - **Optimization:** Automated report generation, saving the analytics team 15 hours per month.
    """)

# --- SKILLS SECTION ---
st.header("💻 Technical Toolbox")
col_s1, col_s2, col_s3 = st.columns(3)

with col_s1:
    st.subheader("Data Science & ML")
    st.write("✔ Supervised/Unsupervised Learning")
    st.write("✔ Ensemble Modeling (XGBoost, RF)")
    st.write("✔ Neural Networks (CNN, RNN)")
    st.write("✔ NLP & Sentiment Analysis")

with col_s2:
    st.subheader("Tools & Tech")
    st.write("✔ Python (Pandas, NumPy, Scikit-learn)")
    st.write("✔ SQL (MySQL, BigQuery)")
    st.write("✔ Power BI & Tableau")
    st.write("✔ GCP & Snowflake")

with col_s3:
    st.subheader("Domain Knowledge")
    st.write("✔ Marketing Analytics (DV360, SA360)")
    st.write("✔ Financial & Retail Analysis")
    st.write("✔ Data Wrangling & QC")
    st.write("✔ Agile Methodologies")

# --- PROJECTS SECTION ---
st.header("🚀 Key Projects")

p1, p2 = st.columns(2)

with p1:
    with st.expander("Retail Sales Optimization Dashboard", expanded=True):
        st.write("**Impact:** Real-time tracking of sales and revenue trends.")
        st.write("**Tech:** Power BI, SQL Automation.")
        st.markdown("[Live Dashboard Link](https://linkedin.com)")

with p2:
    with st.expander("Ensemble Model for Sales Forecasting", expanded=True):
        st.write("**Impact:** High-accuracy trends using RF, Gradient Boosting, and XGBoost.")
        st.write("**Tech:** Python, Scikit-learn, Ensemble Methods.")

with st.expander("Student Performance & Churn Prediction"):
    st.write("**Goal:** Identified customers likely to churn using behavioral patterns.")
    st.write("**Tech:** Logistic Regression, Decision Trees, Random Forest.")

# --- EDUCATION & CERTS ---
st.header("🎓 Education & Certifications")
ce1, ce2 = st.columns(2)

with ce1:
    st.subheader("Education")
    st.write("**B.E. Electrical Engineering**")
    st.write("Mumbai University | Graduated 2017")

with ce2:
    st.subheader("Top Certifications")
    st.write("- NASSCOM Data Science & AI Program (2023)")
    st.write("- Data Analysis Bootcamp 2.0 (2024)")
    st.write("- Power BI & Tableau Certified")
    st.write("- MySQL & MATLAB")

# --- FOOTER ---
st.markdown("---")
st.center_text = st.write("© 2026 Umesh Shelar. Built with Streamlit.")
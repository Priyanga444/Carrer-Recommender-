import streamlit as st

st.set_page_config(
    page_title="AI Career Path Recommender",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
            
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

html, body, [class*="css"]{
    font-family:'Inter',sans-serif !important;
}

[data-testid="stHeader"]{
    background:transparent;
}

.main .block-container{
    max-width:1100px;
    padding-top:0.8rem;
    padding-bottom:0.5rem;
}

/* Hero */

.hero{
    background:#4F46E5;
    border-radius:20px;
    padding:2.5rem;
    text-align:center;
    color:white;
    margin-bottom:1rem;
}

.hero h1{
    font-size:2.5rem;
    margin-bottom:0.5rem;
    font-weight:700;
}

.hero p{
    font-size:0.95rem;
    opacity:0.95;
    max-width:650px;
    margin:auto;
}

/* Stats */

.stat-card{
    background:#F5F7FF;
    border:1px solid #E5E7EB;
    border-radius:14px;
    padding:1rem;
    text-align:center;
    margin-bottom:1rem;
}

.stat-number{
    font-size:1.8rem;
    font-weight:700;
    color:#4F46E5;
}

.stat-label{
    font-size:0.8rem;
    color:#666;
}

/* Features */

.feature-card{
    background:white;
    border:1px solid #E5E7EB;
    border-radius:14px;
    padding:1rem;
    margin-bottom:0.8rem;
    height:140px;
}

.feature-title{
    font-size:0.95rem;
    font-weight:600;
    margin-bottom:6px;
    color:#111;
}

.feature-desc{
    font-size:0.8rem;
    color:#666;
    line-height:1.5;
}

/* Steps */

.step-card{
    background:#F5F7FF;
    border-radius:14px;
    padding:0.9rem;
    text-align:center;
    height:120px;
}

.step-number{
    width:30px;
    height:30px;
    border-radius:50%;
    background:#4F46E5;
    color:white;
    display:flex;
    align-items:center;
    justify-content:center;
    margin:auto;
    margin-bottom:8px;
    font-size:13px;
    font-weight:600;
}

/* CTA */

.cta{
    background:#F5F7FF;
    border-radius:16px;
    padding:1.5rem;
    text-align:center;
    margin-top:1rem;
    margin-bottom:1rem;
}

/* Button */

.stButton > button{
    width:250px;
    height:50px;
    background:#4F46E5 !important;
    color:white !important;
    border:none !important;
    border-radius:10px !important;
    font-size:0.95rem !important;
    font-weight:600 !important;
    display:block;
    margin:auto;
    padding:0.25rem 1rem !important;
}

.stButton > button:hover {
    background: #4338CA !important;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background:  !important;
    border-right: none !important;
}
section[data-testid="stSidebar"] * {
    color: #ffffff !important;
}
    
}

</style>
""", unsafe_allow_html=True)

# HERO

st.markdown("""
<div class="hero">
    <h1>🎯 AI Career Path Recommender</h1>
    <p>
        Get personalized career recommendations, AI-generated roadmaps,
        entrance exam guidance and college suggestions based on your
        marks, interests and background.
    </p>
</div>
""", unsafe_allow_html=True)

# STATS

c1, c2, c3 = st.columns(3)

with c1:
    st.markdown("""
    <div class="stat-card">
        <div class="stat-number">16+</div>
        <div class="stat-label">Career Paths</div>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown("""
    <div class="stat-card">
        <div class="stat-number">98%</div>
        <div class="stat-label">ML Accuracy</div>
    </div>
    """, unsafe_allow_html=True)

with c3:
    st.markdown("""
    <div class="stat-card">
        <div class="stat-number">800+</div>
        <div class="stat-label">Student Profiles</div>
    </div>
    """, unsafe_allow_html=True)

# FEATURES

left, right = st.columns(2)

with left:
    st.markdown("""
    <div class="feature-card">
        <div style="font-size:1.5rem;">🧠</div>
        <div class="feature-title">ML Career Prediction</div>
        <div class="feature-desc">
            Random Forest model predicts the best career options using academic data.
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="feature-card">
        <div style="font-size:1.5rem;">🗣️</div>
        <div class="feature-title">Tamil & English Support</div>
        <div class="feature-desc">
            Career guidance available in both Tamil and English.
        </div>
    </div>
    """, unsafe_allow_html=True)

with right:
    st.markdown("""
    <div class="feature-card">
        <div style="font-size:1.5rem;">🤖</div>
        <div class="feature-title">AI Roadmap Generation</div>
        <div class="feature-desc">
            Personalized 5-year career roadmap generated using LLM.
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="feature-card">
        <div style="font-size:1.5rem;">🔒</div>
        <div class="feature-title">Secure Storage</div>
        <div class="feature-desc">
            PostgreSQL database with secure authentication.
        </div>
    </div>
    """, unsafe_allow_html=True)

# HOW IT WORKS

st.markdown("### How It Works")

s1, s2, s3, s4 = st.columns(4)

steps = [
    ("1", "Enter Profile"),
    ("2", "ML Predicts"),
    ("3", "AI Generates"),
    ("4", "View Results")
]

for col, (num, text) in zip([s1, s2, s3, s4], steps):
    with col:
        st.markdown(f"""
        <div class="step-card">
            <div class="step-number">{num}</div>
            <div style="font-size:13px;font-weight:600;">{text}</div>
        </div>
        """, unsafe_allow_html=True)

# CTA

st.markdown("""
<div class="cta">
    <h3 style="margin-bottom:8px;">Ready to Find Your Career?</h3>
    <p style="color:#666;font-size:14px;">
        Get your personalized AI-powered career guidance now.
    </p>
</div>
""", unsafe_allow_html=True)

# CENTER BUTTON

col1, col2, col3 = st.columns([2,1,2])

with col2:
    if st.button("🚀 Get Started"):
        st.switch_page("pages/Career_Recommender.py")
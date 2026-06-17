import streamlit as st
from backend.db_operations import get_student_results

st.set_page_config(
    page_title="My History | Career Recommender",
    page_icon="📜",
    layout="wide"
)

st.markdown("""
<style>
    .result-card {
        background: white;
        border: 1px solid #E0DDF8;
        border-radius: 12px;
        padding: 1.2rem 1.5rem;
        margin-bottom: 1rem;
        border-left: 5px solid #534AB7;
    }
    .score-badge {
        background: #EEEDFE; color: #3C3489;
        padding: 3px 12px; border-radius: 20px;
        font-weight: 600; font-size: 0.85rem;
    }
            /* Admin Sidebar - Same as Career Recommender */
section[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #2d2f8f 0%,
        #1a1c6b 100%
    ) !important;
    border-right: none !important;
}

section[data-testid="stSidebar"] * {
    color: white !important;
}
</style>
""", unsafe_allow_html=True)

if "student" not in st.session_state or not st.session_state.student:
    st.warning("⚠️ Please login first!")
    st.page_link("pages/1_Login_Register.py",
                 label="→ Go to Login", icon="🔐")
    st.stop()

student = st.session_state.student

st.markdown(f"## 📜 My Career History — {student['name']}")
st.markdown("All your past career searches from database.")
st.markdown("---")

results = get_student_results(student["id"])

if not results:
    st.info("🔍 No searches yet! Go to main page.")
    st.page_link("pages/Career_Recommender.py", label="→ Get Career Roadmap",
                 icon="🎯")
else:
    st.markdown(f"**Total searches:** {len(results)}")

    for r in results:
        st.markdown(f"""
<div class="result-card">
    <div style="display:flex; justify-content:space-between;">
        <div>
            <b style="font-size:1.1rem">🥇 {r['career']}</b>
            &nbsp;
            <span class="score-badge">{r['score']}% match</span>
        </div>
        <span style="color:#888">🗓️ {r['date']}</span>
    </div>
    <div style="margin-top:0.5rem;color:#555;font-size:0.88rem">
        🥈 {r['career_2']} ({r['score_2']}%) &nbsp;|&nbsp;
        🥉 {r['career_3']} ({r['score_3']}%)
    </div>
    <div style="margin-top:0.4rem;color:#555;font-size:0.88rem">
        💰 {r['salary_start']} → {r['salary_5yr']}
    </div>
</div>
""", unsafe_allow_html=True)
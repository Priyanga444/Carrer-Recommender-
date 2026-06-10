import streamlit as st
import pandas as pd
from backend.db_operations import get_all_students

st.set_page_config(
    page_title="Admin Dashboard",
    page_icon="🛡️",
    layout="wide"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600&family=DM+Serif+Display&display=swap');

html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }

.admin-header {
    background: #4F46E5;
    padding: 1.8rem 2rem;
    border-radius: 20px;
    color: white;
    margin-bottom: 1.5rem;
    border-bottom: 4px solid #F0A500;
}
.admin-header h2 {
    font-family: 'DM Serif Display', serif;
    font-size: 1.9rem;
    margin: 0;
}
.stat-card {
    background: #F4F5FB;
    border: 1px solid #E0DDF8;
    border-radius: 16px;
    padding: 1.4rem;
    text-align: center;
}
.stat-num {
    font-size: 2.4rem;
    font-weight: 600;
    color: #534AB7;
}
.stat-label {
    color: #888;
    font-size: 0.88rem;
    margin-top: 0.2rem;
}
.stButton > button {
    background: #1E2761;
    color: white;
    border: none;
    border-radius: 12px;
    font-weight: 600;
    width: 100%;
    transition: background 0.2s;
}
.stButton > button:hover { background: #534AB7; }
.stTextInput > div > div {
    border-radius: 10px;
    border: 1px solid #E0DDF8;
}
div[data-testid="stDataFrame"] {
    border-radius: 12px;
    border: 1px solid #E0DDF8;
    overflow: hidden;
}
</style>
""", unsafe_allow_html=True)

if "admin" not in st.session_state or not st.session_state.admin:
    st.markdown("""
    <div class="admin-header">
        <h2>🛡️ Admin Login</h2>
    </div>
    """, unsafe_allow_html=True)

    with st.form("admin_login"):
        u = st.text_input("Username", placeholder="admin")
        p = st.text_input("Password", type="password")
        submitted = st.form_submit_button("Login as Admin →")

    if submitted:
        if u == "Priyanga" and p == "ronaldo":
            st.session_state.admin = {"username": u}
            st.success("✅ Welcome Admin!")
            st.rerun()
        else:
            st.error("❌ Wrong username or password!")

    st.caption("Default: username = admin | password = admin123")
    st.stop()

admin = st.session_state.admin

st.markdown(f"""
<div class="admin-header">
    <h2>🛡️ Admin Dashboard</h2>
    <p style="opacity:0.8;margin:0.3rem 0 0">
    Logged in as: <b>{admin['username']}</b></p>
</div>
""", unsafe_allow_html=True)

if st.button("🚪 Logout"):
    st.session_state.admin = None
    st.rerun()

students = get_all_students()

st.markdown("### 📊 Summary")
c1, c2 = st.columns(2)

with c1:
    st.markdown(f"""
    <div class="stat-card">
        <div class="stat-num">{len(students)}</div>
        <div style="color:#888">👨‍🎓 Total Students</div>
    </div>""", unsafe_allow_html=True)

with c2:
    searched = len([s for s in students
                    if s['career'] != 'Not searched yet'])
    st.markdown(f"""
    <div class="stat-card">
        <div class="stat-num">{searched}</div>
        <div style="color:#888">🔍 Students Searched</div>
    </div>""", unsafe_allow_html=True)

st.markdown("---")
st.markdown("### 👨‍🎓 All Students")

search = st.text_input("🔍 Search by name or email")

if students:
    df = pd.DataFrame(students)
    if search:
        mask = (
            df["name"].str.contains(search, case=False, na=False) |
            df["email"].str.contains(search, case=False, na=False)
        )
        df = df[mask]

    st.dataframe(df, use_container_width=True, height=400)
    st.caption(f"Showing {len(df)} students")

    csv = df.to_csv(index=False)
    st.download_button(
        "📥 Export CSV",
        data=csv,
        file_name="students.csv",
        mime="text/csv"
    )
else:
    st.info("No students registered yet.")

st.markdown("---")
st.caption("🛡️ Admin Panel · Career Recommender · MCA Project")
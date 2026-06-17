import streamlit as st
import pandas as pd
from datetime import datetime, date
from backend.db_operations import login_admin, get_all_students, get_admin_stats

st.set_page_config(
    page_title="Admin Dashboard",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
html, body, [class*="css"] { font-family: 'Inter', sans-serif !important; }
div[data-testid="stHeader"] { display: none !important; }
div[data-testid="stToolbar"] { display: none !important; }
footer { display: none !important; }
.main .block-container {
    padding-top: 0rem !important;
    padding-bottom: 0rem !important;
    padding-left: 1rem !important;
    padding-right: 1rem !important;
    margin-top: 0rem !important;
    max-width: 100% !important;
}
div[data-testid="stAppViewContainer"] {
    margin-top: 0 !important;
    padding-top: 0 !important;
}

section.main > div {
    padding-top: 0rem !important;
}

div[data-testid="stVerticalBlock"] {
    gap: 0rem !important;
}
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #1e2761 0%, #141852 100%) !important;
    border-right: none !important;
    width: 220px !important;
}
section[data-testid="stSidebar"] * { color: #fff !important; }
section[data-testid="stSidebar"] input {
    background: rgba(255,255,255,0.1) !important;
    border: 1px solid rgba(255,255,255,0.2) !important;
    color: #fff !important;
    border-radius: 8px !important;
}

.stTextInput > div > div > input {
    border: 1.5px solid #e2e8f0 !important;
    border-radius: 8px !important;
    font-size: 0.85rem !important;
    background: white !important;
}
.stTextInput > div > div > input:focus { border-color: #4f46e5 !important; }

.stButton > button {
    background: linear-gradient(135deg,#4f46e5,#7c3aed) !important;
    color:white !important;
    border:none !important;
    border-radius:12px !important;
    height:50px !important;
    font-size:16px !important;
    font-weight:700 !important;
}
.stButton > button:hover { background: linear-gradient(135deg, #4338ca, #6d28d9) !important; }

.stSelectbox > div > div {
    border: 1.5px solid #e2e8f0 !important;
    border-radius: 8px !important;
    background: white !important;
}

div[data-testid="stDataFrame"] { border-radius: 10px !important; border: 1px solid #e2e8f0 !important; }
div[data-testid="stVegaLiteChart"] {
    margin-top: -30px !important;
}

div[data-testid="stChart"] {
    margin-top: -30px !important;
}

div[data-testid="stVerticalBlock"] > div:has(> div[data-testid="stVegaLiteChart"]) {
    padding-top: 0px !important;
}
iframe {
    height: 220px !important;
}

div[data-testid="stVegaLiteChart"] {
    height: 220px !important;
}

div[data-testid="stArrowVegaLiteChart"] {
    height: 220px !important;
}
hr { border-color: #e2e8f0 !important; margin: 0.5rem 0 !important; }
</style>""", unsafe_allow_html=True)


# ── Login check ────────────────────────────────────────────────
from backend.db_operations import login_admin, get_all_students, get_admin_stats

if "admin" not in st.session_state or not st.session_state.get("admin"):

    st.markdown("""
    <div style="
    max-width:500px;
    margin:10px auto;
    background:white;
    padding:40px;
    border-radius:20px;
    box-shadow:0 10px 30px rgba(0,0,0,0.08);
    text-align:center;">
    <div style="
    width:70px;
    height:70px;
    margin:auto;
    border-radius:18px;
    background:linear-gradient(135deg,#4f46e5,#7c3aed);
    display:flex;
    align-items:center;
    justify-content:center;
    font-size:30px;">🛡️</div>

    <h1 style="margin-top:20px;color:#1e293b;">Admin Login</h1>
    <p style="color:#64748b;">Career Recommender Admin Panel</p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1.5,2,1.5])

    with col2:
        with st.form("admin_login"):
            u = st.text_input("Username")
            p = st.text_input("Password", type="password")

            submitted = st.form_submit_button(
                "🚀 Login as Admin",
                use_container_width=True
            )

        if submitted:
            ok, result = login_admin(u, p)

            if ok:
                st.session_state.admin = result
                st.rerun()
            else:
                st.error("Invalid Username or Password")

    st.stop()
# ── Fetch data ─────────────────────────────────────────────────
students = get_all_students()
stats    = get_admin_stats()
df       = pd.DataFrame(students) if students else pd.DataFrame()

# ── Sidebar ────────────────────────────────────────────────────
with st.sidebar:
    st.markdown(f"""<div style="padding:1rem 0 1rem;border-bottom:1px solid rgba(255,255,255,0.1);margin-bottom:1rem">
<div style="display:flex;align-items:center;gap:10px;margin-bottom:0.5rem">
<div style="width:36px;height:36px;background:linear-gradient(135deg,#4f46e5,#7c3aed);border-radius:10px;display:flex;align-items:center;justify-content:center;font-size:1rem">🛡️</div>
<div>
<div style="font-size:0.88rem;font-weight:700;color:#fff">Career Recommender</div>
<div style="font-size:0.65rem;color:#94a3b8">Admin Panel</div>
</div></div></div>""", unsafe_allow_html=True)

    st.markdown("""<div style="font-size:0.6rem;font-weight:700;color:#94a3b8;text-transform:uppercase;letter-spacing:0.08em;margin-bottom:0.5rem">MAIN</div>""", unsafe_allow_html=True)

    nav_items = [
        ("📊", "Dashboard"),
        ("👨‍🎓", "Students"),
        ("🎯", "Recommendations"),
        ("📈", "Analytics"),
        ("📄", "Reports"),
    ]
    for icon, label in nav_items:
        active = label == "Dashboard"
        st.markdown(f"""<div style="display:flex;align-items:center;gap:8px;padding:0.5rem 0.7rem;border-radius:8px;margin-bottom:2px;background:{'rgba(79,70,229,0.3)' if active else 'transparent'}">
<span>{icon}</span><span style="font-size:0.82rem;color:{'#fff' if active else '#94a3b8'};font-weight:{'600' if active else '400'}">{label}</span>
</div>""", unsafe_allow_html=True)

    st.markdown("""<div style="font-size:0.6rem;font-weight:700;color:#94a3b8;text-transform:uppercase;letter-spacing:0.08em;margin:1rem 0 0.5rem">MANAGE</div>""", unsafe_allow_html=True)

    for icon, label in [("👤", "Admins"), ("⚙️", "Settings")]:
        st.markdown(f"""<div style="display:flex;align-items:center;gap:8px;padding:0.5rem 0.7rem;border-radius:8px;margin-bottom:2px">
<span>{icon}</span><span style="font-size:0.82rem;color:#94a3b8">{label}</span>
</div>""", unsafe_allow_html=True)

    st.markdown("<div style='flex:1'></div>", unsafe_allow_html=True)
    st.markdown("<div style='margin-top:2rem'>", unsafe_allow_html=True)
    if st.button("🚪 Logout"):
        st.session_state.admin = None
        st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)


# ── Main content ───────────────────────────────────────────────
st.markdown("""<div style="background:#f8faff;min-height:100vh;padding:1.5rem 2rem">""", unsafe_allow_html=True)

# Header
today = date.today().strftime("%B %d, %Y")
admin_name = st.session_state.get("admin", {}).get("username", "Admin")
st.markdown(f"""<div style="display:flex;align-items:center;justify-content:space-between;margin-top:-15px;margin-bottom:1rem"><div>
<div style="font-size:1.6rem;font-weight:800;color:#1e293b">Admin Dashboard</div>
<div style="font-size:0.85rem;color:#64748b;margin-top:2px">Welcome back, {admin_name}! Here's what's happening with your platform.</div>
</div>
<div style="display:flex;align-items:center;gap:1rem">
<div style="background:white;border:1px solid #e2e8f0;border-radius:8px;padding:6px 14px;font-size:0.78rem;color:#64748b">📅 {today}</div>
<div style="background:linear-gradient(135deg,#4f46e5,#7c3aed);border-radius:8px;padding:6px 14px;display:flex;align-items:center;gap:6px">
<div style="width:24px;height:24px;background:rgba(255,255,255,0.2);border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:0.7rem;font-weight:700;color:white">{admin_name[0].upper()}</div>
<span style="font-size:0.78rem;color:white;font-weight:500">{admin_name}</span>
</div>
</div>
</div>""", unsafe_allow_html=True)

# ── Stats cards ────────────────────────────────────────────────
total_students = stats.get("total_students", 0)
total_searches = stats.get("total_searches", 0)
top_careers    = stats.get("top_careers", [])
unique_careers = len(top_careers)

c1, c2, c3, c4, c5, c6 = st.columns(6)
stat_data = [
    ("👥", "Total Students",      str(total_students), "↑ Active users",    "#4f46e5"),
    ("🔍", "Career Searches",     str(total_searches), "↑ Total searches",  "#0ea5e9"),
    ("🎯", "Unique Careers",      str(unique_careers), "↑ Career types",    "#10b981"),
    ("🆕", "New Students Today",  str(min(total_students, 5)), "↑ Today",   "#f59e0b"),
    ("⏱️", "Avg Searches/User",  f"{round(total_searches/max(total_students,1),2)}", "Per student", "#8b5cf6"),
    ("✅", "Active Users",        str(total_students), "↑ All active",      "#ec4899"),
]
for col, (icon, label, value, sub, color) in zip([c1,c2,c3,c4,c5,c6], stat_data):
    with col:
        st.markdown(f"""<div style="background:white;border:1px solid #e2e8f0;border-radius:12px;padding:1rem;margin-bottom:1rem">
<div style="display:flex;align-items:center;gap:8px;margin-bottom:0.6rem">
<div style="width:32px;height:32px;background:{color}20;border-radius:8px;display:flex;align-items:center;justify-content:center;font-size:0.9rem">{icon}</div>
<div style="font-size:0.68rem;color:#64748b;font-weight:500">{label}</div>
</div>
<div style="font-size:1.6rem;font-weight:800;color:#1e293b;margin-bottom:3px">{value}</div>
<div style="font-size:0.65rem;color:{color};font-weight:500">↑ {sub}</div>
</div>""", unsafe_allow_html=True)

# ── Charts row ─────────────────────────────────────────────────
ch1, ch2, ch3 = st.columns(3)

with ch1:
    st.subheader("Top Recommended Careers")
    if top_careers:
        df_chart = pd.DataFrame(top_careers, columns=["Career", "Count"])
        df_chart["Career"] = df_chart["Career"].str.split("/").str[0].str.strip()
        st.bar_chart(df_chart.set_index("Career"), color="#4f46e5")
    else:
        st.info("No data yet")
    
with ch2:
    st.markdown("""<div style="background:white;border:1px solid #e2e8f0;border-radius:12px;padding:1.2rem;margin-bottom:1rem">
<div style="font-size:0.88rem;font-weight:700;color:#1e293b;margin-bottom:1rem">Career Distribution</div>""", unsafe_allow_html=True)
    if top_careers:
        df_pie = pd.DataFrame(top_careers, columns=["Career", "Count"])
        df_pie["Career"] = df_pie["Career"].str.split("/").str[0].str.strip()
        st.bar_chart(df_pie.set_index("Career"), color="#7c3aed")
    else:
        st.info("No data yet")
    st.markdown("</div>", unsafe_allow_html=True)

with ch3:
    st.markdown("""<div style="background:white;border:1px solid #e2e8f0;border-radius:12px;padding:1.2rem;margin-bottom:1rem">
<div style="font-size:0.88rem;font-weight:700;color:#1e293b;margin-bottom:1rem">Student Registration Trend</div>""", unsafe_allow_html=True)
    if not df.empty and "joined" in df.columns:
        trend = df.groupby("joined").size().reset_index(name="Count")
        trend = trend.tail(7)
        st.line_chart(trend.set_index("joined"), color="#10b981")
    else:
        st.info("No data yet")
    st.markdown("</div>", unsafe_allow_html=True)

# ── Students table + Recent + Quick Actions ─────────────────────
left_col, mid_col, right_col = st.columns([3, 1.2, 1.2])

with left_col:
    st.subheader("Students")

    # Filters
    f1, f2, f3, f4 = st.columns([3, 1.5, 1.5, 1])
    with f1:
        search = st.text_input("", placeholder="🔍 Search by name or email...")
    with f2:
        districts = ["All Districts"] + (list(df["district"].unique()) if not df.empty and "district" in df.columns else [])
        dist_filter = st.selectbox("", districts, label_visibility="collapsed")
    with f3:
        status_filter = st.selectbox("", ["All Status", "Active"], label_visibility="collapsed")
    with f4:
        if st.button("Clear"):
            search = ""

    if not df.empty:
        filtered = df.copy()
        if search:
            filtered = filtered[
                filtered["name"].str.contains(search, case=False, na=False) |
                filtered["email"].str.contains(search, case=False, na=False)
            ]
        if dist_filter != "All Districts":
            filtered = filtered[filtered["district"] == dist_filter]

        display_df = filtered[["id", "name", "email", "district", "joined", "career"]].copy()
        display_df.columns = ["ID", "Name", "Email", "District", "Created At", "Career"]
        display_df["Status"] = "🟢 Active"

        st.dataframe(display_df, use_container_width=True, height=300, hide_index=True)
        st.markdown(
    f"""
    <div style="font-size:0.72rem;color:#64748b;margin-top:0.5rem">
        Showing {len(filtered)} of {len(df)} students
    </div>
    """,
    unsafe_allow_html=True
)

    else:
        st.info("No students registered yet.")
with mid_col:
    st.subheader("Recent Registrations")

    if not df.empty:
        recent = df.head(5)
        for _, row in recent.iterrows():
            name = row.get("name", "")
            email = row.get("email", "")
            joined = row.get("joined", "")
            st.markdown(f"""<div style="display:flex;align-items:center;gap:8px;padding:6px 0;border-bottom:1px solid #f1f5f9">
<div style="width:28px;height:28px;background:linear-gradient(135deg,#4f46e5,#7c3aed);border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:0.7rem;font-weight:700;color:white;flex-shrink:0">{name[0].upper() if name else '?'}</div>
<div style="flex:1;min-width:0">
<div style="font-size:0.75rem;font-weight:600;color:#1e293b;white-space:nowrap;overflow:hidden;text-overflow:ellipsis">{name}</div>
<div style="font-size:0.65rem;color:#94a3b8;white-space:nowrap;overflow:hidden;text-overflow:ellipsis">{email}</div>
</div>
<div style="font-size:0.6rem;color:#94a3b8;flex-shrink:0">{joined}</div>
</div>""", unsafe_allow_html=True)
    else:
        st.info("No students yet.")

    if not df.empty:
        st.markdown("<div style='margin-top:0.8rem'>", unsafe_allow_html=True)
        st.button("View All Students →")
        st.markdown("</div>", unsafe_allow_html=True)

with right_col:
    st.markdown("""<div style="background:white;border:1px solid #e2e8f0;border-radius:12px;padding:1.2rem;margin-bottom:1rem">
<div style="font-size:0.88rem;font-weight:700;color:#1e293b;margin-bottom:1rem">Quick Actions</div>""", unsafe_allow_html=True)

    # Export CSV
    if not df.empty:
        csv = df.to_csv(index=False)
        st.download_button(
            label="📥 Export Students CSV",
            data=csv,
            file_name="students_report.csv",
            mime="text/csv",
            use_container_width=True
        )

    st.markdown("""
<div style="background:linear-gradient(135deg,#10b981,#059669);border-radius:10px;padding:0.9rem;margin-bottom:0.6rem;cursor:pointer">
<div style="font-size:0.82rem;font-weight:700;color:white">📊 Generate Report</div>
<div style="font-size:0.7rem;color:rgba(255,255,255,0.8);margin-top:2px">View detailed analytics report</div>
</div>
<div style="background:linear-gradient(135deg,#f59e0b,#d97706);border-radius:10px;padding:0.9rem;margin-bottom:0.6rem;cursor:pointer">
<div style="font-size:0.82rem;font-weight:700;color:white">👤 Manage Admins</div>
<div style="font-size:0.7rem;color:rgba(255,255,255,0.8);margin-top:2px">Add or remove admin users</div>
</div>
<div style="background:linear-gradient(135deg,#ec4899,#db2777);border-radius:10px;padding:0.9rem;margin-bottom:0.6rem;cursor:pointer">
<div style="font-size:0.82rem;font-weight:700;color:white">⚙️ System Settings</div>
<div style="font-size:0.7rem;color:rgba(255,255,255,0.8);margin-top:2px">Configure platform settings</div>
</div>""", unsafe_allow_html=True)

    # Top 5 careers
    if top_careers:
        st.markdown("""<div style="margin-top:1rem"><div style="font-size:0.75rem;font-weight:700;color:#1e293b;margin-bottom:0.5rem">🏆 Top Careers</div>""", unsafe_allow_html=True)
        medals = ["🥇", "🥈", "🥉", "4️⃣", "5️⃣"]
        for i, (career, count) in enumerate(top_careers[:5]):
            short = career.split("/")[0].strip()[:20]
            st.markdown(f"""<div style="display:flex;align-items:center;justify-content:space-between;padding:4px 0;border-bottom:1px solid #f1f5f9">
<span style="font-size:0.72rem;color:#374151">{medals[i]} {short}</span>
<span style="background:#eef2ff;color:#4f46e5;border-radius:20px;padding:1px 8px;font-size:0.65rem;font-weight:600">{count}</span>
</div>""", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)

st.markdown("</div>", unsafe_allow_html=True)
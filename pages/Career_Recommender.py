import streamlit as st
import pickle
import numpy as np
import requests
from backend.db_operations import (
    save_student_profile, save_career_result
)
st.set_page_config(
    page_title="AI Career Path Recommender",
    page_icon="🎯",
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
    padding-left: 0rem !important;
    padding-right: 0rem !important;
    margin-top: -2rem !important;
    max-width: 100% !important;
}
/* Sidebar */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #2d2f8f 0%, #1a1c6b 100%) !important;
    border-right: none !important;
    width: 240px !important;
}
section[data-testid="stSidebar"] * { color: #fff !important; }
section[data-testid="stSidebar"] .stRadio label { color: #cbd5e1 !important; font-size: 0.85rem !important; }
section[data-testid="stSidebar"] input {
    background: rgba(255,255,255,0.1) !important;
    border: 1px solid rgba(255,255,255,0.2) !important;
    color: #fff !important;
    border-radius: 8px !important;
}
section[data-testid="stSidebar"] .stTextInput label { color: #94a3b8 !important; font-size: 0.75rem !important; }

/* All inputs */
.stTextInput > div > div > input {
    border: 1.5px solid #e2e8f0 !important;
    border-radius: 10px !important;
    font-size: 0.88rem !important;
    padding: 8px 12px !important;
    background: white !important;
    color: #111 !important;
}
.stTextInput > div > div > input:focus {
    border-color: #4f46e5 !important;
    box-shadow: 0 0 0 3px rgba(79,70,229,0.1) !important;
}
.stTextInput label { font-size: 0.78rem !important; color: #64748b !important; font-weight: 500 !important; }

/* Selectbox */
.stSelectbox > div > div {
    border: 1.5px solid #e2e8f0 !important;
    border-radius: 10px !important;
    background: white !important;
    color: #111 !important;
}
.stSelectbox > div > div:focus-within { border-color: #4f46e5 !important; }
.stSelectbox label { font-size: 0.78rem !important; color: #64748b !important; font-weight: 500 !important; }

/* Slider */
.stSlider label { font-size: 0.78rem !important; color: #64748b !important; font-weight: 500 !important; }
.stSlider > div > div > div > div { background: #4f46e5 !important; }

/* Button */
.stButton > button {
    background: linear-gradient(135deg, #4f46e5, #7c3aed) !important;
    color: white !important;
    border: none !important;
    border-radius: 14px !important;
    padding: 0.9rem 2rem !important;
    min-height: 55px !important;
    min-width: 260px !important;
    width: 100% !important;
    font-size: 1rem !important;
    font-weight: 700 !important;
        
    box-shadow: 0 6px 20px rgba(79,70,229,0.35) !important;
}
.stButton > button:hover { background: linear-gradient(135deg, #4338ca, #6d28d9) !important; }

/* Progress */
.stProgress > div > div > div { background: #4f46e5 !important; }
.stProgress > div > div { background: #e2e8f0 !important; }

/* Metric */
div[data-testid="metric-container"] {
    background: white !important;
    border: 1px solid #e2e8f0 !important;
    border-radius: 12px !important;
    padding: 1rem !important;
}
</style>""", unsafe_allow_html=True)


@st.cache_resource
def load_models():
    model       = pickle.load(open("model/career_model.pkl",    "rb"))
    le_stream   = pickle.load(open("model/le_stream.pkl",       "rb"))
    le_interest = pickle.load(open("model/le_interest.pkl",     "rb"))
    le_income   = pickle.load(open("model/le_income.pkl",       "rb"))
    le_career   = pickle.load(open("model/le_career.pkl",       "rb"))
    return model, le_stream, le_interest, le_income, le_career

model, le_stream, le_interest, le_income, le_career = load_models()


def call_groq(prompt, api_key):
    url = "https://api.groq.com/openai/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "llama-3.1-8b-instant",
        "messages": [{"role": "user", "content": prompt}],
        "max_tokens": 1200,
        "temperature": 0.7
    }

    try:
        resp = requests.post(url, headers=headers, json=payload, timeout=30)
        resp.raise_for_status()
        return resp.json()["choices"][0]["message"]["content"]

    except Exception as e:
        return None

CAREER_DATA = {
    "Data Scientist / ML Engineer": {
        "exams": ["TANCET (MCA)", "NIMCET", "GATE (CS)", "IIT JAM (Optional)"],
        "colleges": ["IIT Madras", "Anna University", "PSG College of Technology", "NIT Trichy"],
        "college_types": ["Government", "Government", "Private", "Government"],
        "salary_start": "4L – 7L", "salary_5yr": "12L – 25L",
        "about": "Data Scientists collect, analyze and interpret complex data to help organizations make better decisions. ML Engineers build intelligent systems using machine learning models.",
        "skills": ["Python & Statistics", "Machine Learning", "Data Visualization", "SQL & Databases"],
        "courses": ["Google Data Analytics", "IBM Data Science", "Coursera ML Course"],
        "jobs": ["Data Analyst", "ML Engineer", "AI Researcher", "Data Engineer"],
        "emoji": "🤖"
    },
    "Software Engineer": {
        "exams": ["TANCET", "NIMCET", "TCS NQT", "Infosys InfyTQ"],
        "colleges": ["Anna University", "NIT Trichy", "VIT Vellore", "SRM Chennai"],
        "college_types": ["Government", "Government", "Private", "Private"],
        "salary_start": "3.5L – 6L", "salary_5yr": "10L – 20L",
        "about": "Software Engineers design, develop and maintain software systems. They work on web apps, mobile apps, and enterprise solutions across various industries.",
        "skills": ["Programming (Java/Python)", "Web Development", "Problem Solving", "System Design"],
        "courses": ["Full Stack Development", "Java Certification", "AWS Cloud"],
        "jobs": ["Backend Developer", "Frontend Developer", "Full Stack", "DevOps Engineer"],
        "emoji": "💻"
    },
    "Doctor / MBBS": {
        "exams": ["NEET UG", "AIIMS", "JIPMER", "NEET PG (later)"],
        "colleges": ["Madras Medical College", "Stanley Medical", "Kilpauk Medical", "JIPMER Puducherry"],
        "college_types": ["Government", "Government", "Government", "Government"],
        "salary_start": "6L – 10L", "salary_5yr": "15L – 40L",
        "about": "Doctors diagnose and treat illnesses, injuries and medical conditions. They work in hospitals, clinics and research institutions to improve public health.",
        "skills": ["Medical Knowledge", "Patient Care", "Diagnosis", "Research"],
        "courses": ["MBBS", "MD/MS Specialization", "USMLE (optional)"],
        "jobs": ["General Physician", "Surgeon", "Specialist", "Medical Researcher"],
        "emoji": "🏥"
    },
    "Chartered Accountant": {
        "exams": ["CA Foundation", "CA Intermediate", "CA Final"],
        "colleges": ["ICAI Chennai", "Loyola College", "PSG College", "Madras Christian College"],
        "college_types": ["Government", "Private", "Private", "Private"],
        "salary_start": "5L – 8L", "salary_5yr": "15L – 30L",
        "about": "Chartered Accountants manage financial records, auditing, taxation and financial planning for individuals and organizations.",
        "skills": ["Accounting", "Taxation", "Auditing", "Financial Analysis"],
        "courses": ["CA Foundation", "ACCA", "CMA India"],
        "jobs": ["Tax Consultant", "Auditor", "CFO", "Financial Advisor"],
        "emoji": "📊"
    },
    "Lawyer / LLB": {
        "exams": ["CLAT", "LSAT India", "AILET", "Tamil Nadu Law Entrance"],
        "colleges": ["School of Excellence in Law", "SRM Law School", "Madras Law College", "SASTRA Law"],
        "college_types": ["Government", "Private", "Government", "Private"],
        "salary_start": "3L – 6L", "salary_5yr": "8L – 20L",
        "about": "Lawyers represent clients in legal matters, provide legal advice, draft documents and argue cases in courts of law.",
        "skills": ["Legal Research", "Communication", "Critical Thinking", "Drafting"],
        "courses": ["LLB", "LLM", "Bar Council Enrollment"],
        "jobs": ["Corporate Lawyer", "Criminal Lawyer", "Judge", "Legal Advisor"],
        "emoji": "⚖️"
    },
    "TNPSC / Government Job": {
        "exams": ["TNPSC Group 1/2/4", "SSC CGL", "RRB", "UPSC (optional)"],
        "colleges": ["Any Govt College", "Periyar Univ", "Annamalai Univ", "Bharathidasan Univ"],
        "college_types": ["Government", "Government", "Government", "Government"],
        "salary_start": "3L – 5L", "salary_5yr": "6L – 10L",
        "about": "Government job holders serve the public through administrative roles, providing stability, good pay and social respect in Tamil Nadu.",
        "skills": ["General Knowledge", "Tamil", "Aptitude", "Current Affairs"],
        "courses": ["TNPSC Coaching", "Vision IAS", "Tamil Nadu Govt Schemes"],
        "jobs": ["Revenue Officer", "VAO", "Police Officer", "Block Development Officer"],
        "emoji": "🏛️"
    },
    "UPSC / IAS / IPS": {
        "exams": ["UPSC Prelims", "UPSC Mains", "UPSC Interview"],
        "colleges": ["Any Degree College", "IAS Coaching Centres"],
        "college_types": ["Government", "Private"],
        "salary_start": "7L – 10L", "salary_5yr": "12L – 18L",
        "about": "IAS/IPS officers are elite civil servants who administer districts, states and central government departments. Highly respected role in India.",
        "skills": ["General Studies", "Essay Writing", "Current Affairs", "Leadership"],
        "courses": ["Vision IAS", "Insights IAS", "Self Study"],
        "jobs": ["District Collector", "Superintendent of Police", "Secretary", "Ambassador"],
        "emoji": "🎖️"
    },
    "Teacher / Professor": {
        "exams": ["TET", "CTET", "NET/SET", "B.Ed Entrance"],
        "colleges": ["TN Teachers Education Univ", "Alagappa Univ", "Bharathidasan Univ", "Madurai Kamaraj Univ"],
        "college_types": ["Government", "Government", "Government", "Government"],
        "salary_start": "2.5L – 4L", "salary_5yr": "5L – 8L",
        "about": "Teachers and professors educate students, shape future generations and contribute to society through knowledge sharing in schools and colleges.",
        "skills": ["Subject Expertise", "Communication", "Patience", "Curriculum Design"],
        "courses": ["B.Ed", "M.Ed", "NET/SET Preparation"],
        "jobs": ["School Teacher", "College Lecturer", "Professor", "Education Officer"],
        "emoji": "📚"
    },
    "Entrepreneur / MBA": {
        "exams": ["CAT", "MAT", "TANCET MBA", "XAT"],
        "colleges": ["IIM Trichy", "Great Lakes Chennai", "PSG IMB Coimbatore", "Loyola IMB"],
        "college_types": ["Government", "Private", "Private", "Private"],
        "salary_start": "4L – 8L", "salary_5yr": "12L – 25L",
        "about": "Entrepreneurs start and run businesses. MBA graduates manage operations, strategy and growth in companies across all sectors.",
        "skills": ["Leadership", "Marketing", "Finance", "Strategic Thinking"],
        "courses": ["MBA", "CFA", "Digital Marketing"],
        "jobs": ["Business Owner", "Product Manager", "Consultant", "Brand Manager"],
        "emoji": "🚀"
    },
    "Bank PO / CA": {
        "exams": ["IBPS PO", "SBI PO", "RBI Grade B", "CA Foundation"],
        "colleges": ["Any Commerce College", "Loyola College", "Madras Christian College", "PSG College"],
        "college_types": ["Government", "Private", "Private", "Private"],
        "salary_start": "4L – 6L", "salary_5yr": "8L – 14L",
        "about": "Bank Probationary Officers manage banking operations, customer relations and financial services in public and private sector banks.",
        "skills": ["Banking Knowledge", "Numerical Ability", "Communication", "Finance"],
        "courses": ["IBPS Coaching", "CA Foundation", "Banking Diploma"],
        "jobs": ["Branch Manager", "Loan Officer", "Investment Banker", "Finance Manager"],
        "emoji": "🏦"
    },
    "Business Analyst": {
        "exams": ["TANCET MBA", "CAT", "MAT", "GMAT"],
        "colleges": ["IIM Trichy", "PSG IMB", "Anna Univ MBA", "Great Lakes"],
        "college_types": ["Government", "Private", "Government", "Private"],
        "salary_start": "3.5L – 6L", "salary_5yr": "10L – 18L",
        "about": "Business Analysts bridge the gap between business needs and technology solutions by analyzing data and processes to improve business performance.",
        "skills": ["Data Analysis", "SQL", "Excel", "Business Communication"],
        "courses": ["Business Analytics", "Power BI", "Tableau"],
        "jobs": ["Business Analyst", "Product Analyst", "Data Analyst", "Strategy Consultant"],
        "emoji": "📈"
    },
    "Pharmacist / Nurse": {
        "exams": ["NEET", "TN Nursing Entrance", "JENPAS", "B.Pharm Entrance"],
        "colleges": ["Sri Ramachandra Univ", "SRM Pharmacy", "Manipal Nursing", "JSS Pharmacy"],
        "college_types": ["Private", "Private", "Private", "Private"],
        "salary_start": "2.5L – 4.5L", "salary_5yr": "5L – 9L",
        "about": "Pharmacists dispense medications and advise patients. Nurses provide direct patient care and support doctors in clinical settings.",
        "skills": ["Medical Knowledge", "Patient Care", "Drug Knowledge", "Clinical Skills"],
        "courses": ["B.Pharm", "B.Sc Nursing", "M.Pharm"],
        "jobs": ["Clinical Pharmacist", "Staff Nurse", "Hospital Pharmacist", "Medical Rep"],
        "emoji": "💊"
    },
    "Lab Technician": {
        "exams": ["DMLT Entrance", "JENPAS", "State Para-Medical Entrance"],
        "colleges": ["Govt Medical College Labs", "Sri Ramachandra", "Chettinad Health Sciences", "SRM"],
        "college_types": ["Government", "Private", "Private", "Private"],
        "salary_start": "2L – 3.5L", "salary_5yr": "4L – 7L",
        "about": "Lab Technicians perform diagnostic tests and analyze samples to help doctors diagnose and treat diseases in hospitals and diagnostic centers.",
        "skills": ["Lab Techniques", "Sample Analysis", "Medical Equipment", "Accuracy"],
        "courses": ["DMLT", "BMLT", "MLT Certification"],
        "jobs": ["Medical Lab Tech", "Pathology Tech", "Blood Bank Tech", "Research Assistant"],
        "emoji": "🔬"
    },
    "Journalist / Media": {
        "exams": ["IIMC Entrance", "ACJ Entrance", "Symbiosis Entrance"],
        "colleges": ["ACJ Chennai", "Madras Univ Journalism", "SRM Media School", "Loyola Media"],
        "college_types": ["Private", "Government", "Private", "Private"],
        "salary_start": "2.5L – 4L", "salary_5yr": "5L – 10L",
        "about": "Journalists and media professionals logigather, verify and report news. They work in print, digital, TV and radio media organizations.",
        "skills": ["Writing", "Research", "Communication", "Digital Media"],
        "courses": ["B.A Journalism", "M.A Mass Communication", "Digital Journalism"],
        "jobs": ["Reporter", "Editor", "Content Creator", "PR Manager"],
        "emoji": "📰"
    },
    "Accountant / Finance": {
        "exams": ["B.Com Entrance", "CA Foundation", "CMA Foundation"],
        "colleges": ["Loyola College", "Madras Christian College", "PSG College", "Presidency College"],
        "college_types": ["Private", "Private", "Private", "Government"],
        "salary_start": "2.5L – 4L", "salary_5yr": "5L – 9L",
        "about": "Accountants manage financial records, prepare tax returns and provide financial analysis for businesses and individuals.",
        "skills": ["Accounting", "Tally", "Excel", "GST & Taxation"],
        "courses": ["B.Com", "Tally Certification", "GST Certification"],
        "jobs": ["Accountant", "Tax Consultant", "Finance Officer", "Auditor"],
        "emoji": "💰"
    },
    "Biology Teacher / Professor": {
        "exams": ["TET", "CTET", "NET/SET Life Sciences", "B.Ed Entrance"],
        "colleges": ["TN Teachers Education Univ", "Bharathidasan Univ", "Alagappa Univ", "Madurai Kamaraj"],
        "college_types": ["Government", "Government", "Government", "Government"],
        "salary_start": "2.5L – 4L", "salary_5yr": "5L – 8L",
        "about": "Biology teachers educate students on life sciences, helping them understand living organisms, ecosystems and preparing them for medical and science careers.",
        "skills": ["Biology Knowledge", "Teaching", "Lab Skills", "Curriculum Design"],
        "courses": ["B.Sc Biology", "B.Ed", "M.Sc Life Sciences"],
        "jobs": ["School Teacher", "College Lecturer", "Biology Tutor", "Science Officer"],
        "emoji": "🌿"
    },
}

# ── Login check ───────────────────────────────────────────────
if "student" not in st.session_state or not st.session_state.student:
    st.markdown("""<div style="display:flex;justify-content:center;align-items:center;min-height:85vh;background:linear-gradient(135deg,#eef2ff,#f8faff);padding:20px"><div style="background:linear-gradient(135deg,#eef2ff,#f8faff);border:1px solid #d8d9ff;border-radius:24px;padding:5rem 3rem;text-align:center;width:520px;min-height:320px;box-shadow:0 10px 30px rgba(79,70,229,0.12)"><div style="font-size:4rem;margin-bottom:20px">🔐</div><div style="font-size:2rem;font-weight:700;color:#111827;margin-bottom:15px">Login Required</div><div style="color:#64748b;font-size:1rem;line-height:1.7">Please login or register to get your AI career roadmap.</div></div></div>""", unsafe_allow_html=True)
    st.markdown("<div style='margin-top:1.5rem'></div>", unsafe_allow_html=True)
    c1, c2, c3 = st.columns([3, 2, 3])
    with c2:
        if st.button("🔐 Login / Register"):
            st.switch_page("pages/1_Login_Register.py")

student = st.session_state.get("student", {})
if not student:
    st.stop()


# ── Sidebar ───────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""<div style="padding:1rem 0 0.5rem;border-bottom:1px solid rgba(255,255,255,0.1);margin-bottom:1rem">
<div style="display:flex;align-items:center;gap:10px;margin-bottom:0.5rem">
<div style="width:36px;height:36px;background:linear-gradient(135deg,#e94560,#c0392b);border-radius:10px;display:flex;align-items:center;justify-content:center;font-size:1.1rem">🎯</div>
<div>
<div style="font-size:0.9rem;font-weight:700;color:#fff">AI Career</div>
<div style="font-size:0.72rem;color:#94a3b8">Recommender</div>
</div></div></div>""", unsafe_allow_html=True)

    st.markdown(f"""<div style="background:rgba(255,255,255,0.08);border-radius:10px;padding:0.7rem 0.9rem;margin-bottom:1rem;display:flex;align-items:center;gap:8px">
<div style="width:28px;height:28px;background:#e94560;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:0.7rem;font-weight:700;color:white">{student['name'][0].upper()}</div>
<div>
<div style="font-size:0.78rem;font-weight:600;color:#fff">{student['name']}</div>
<div style="font-size:0.65rem;color:#94a3b8">{student.get('email','')}</div>
</div></div>""", unsafe_allow_html=True)

    st.markdown("""<div style="margin-bottom:0.5rem">
<div style="font-size:0.62rem;font-weight:700;color:#94a3b8;text-transform:uppercase;letter-spacing:0.08em;padding:0 0.5rem;margin-bottom:0.5rem">Navigation</div>""", unsafe_allow_html=True)

    nav_items = [
        ("🏠", "Home", "pages/Career_Recommender.py"),
        ("🔍", "Career Recommender", "pages/Career_Recommender.py"),
        ("📜", "My History", "pages/2_My_History.py"),
        ("🛡️", "Admin Dashboard", "pages/3_Admin_Dashboard.py"),
    ]
    for icon, label, page in nav_items:
        st.markdown(f"""<div style="display:flex;align-items:center;gap:8px;padding:0.55rem 0.7rem;border-radius:8px;margin-bottom:2px;cursor:pointer;background:rgba(255,255,255,0.05)">
<span style="font-size:0.88rem">{icon}</span>
<span style="font-size:0.82rem;color:#cbd5e1;font-weight:500">{label}</span>
</div>""", unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)
    st.markdown("""<div style="border-top:1px solid rgba(255,255,255,0.1);padding-top:1rem;margin-top:0.5rem">
<div style="font-size:0.62rem;font-weight:700;color:#94a3b8;text-transform:uppercase;letter-spacing:0.08em;margin-bottom:0.5rem">Settings</div>""", unsafe_allow_html=True)

    try:
        api_key = st.secrets["GROQ_API_KEY"]
    except:
        api_key = st.text_input("Groq API Key (Free)", type="password", placeholder="gsk_xxxxxxxxxxxx")
        st.markdown("[Get your free key →](https://console.groq.com)")
    

    lang = st.radio("Output Language", ["English", "Tamil"])

    st.markdown("""<div style="background:linear-gradient(135deg,rgba(233,69,96,0.2),rgba(79,70,229,0.2));border:1px solid rgba(233,69,96,0.3);border-radius:10px;padding:0.7rem;margin-top:1rem;text-align:center">
<div style="font-size:0.75rem;color:#fbbf24;font-weight:600">⭐ All tools are 100% free to use!</div>
</div></div>""", unsafe_allow_html=True)


# ── Main area ─────────────────────────────────────────────────
st.markdown("""<div style="background:linear-gradient(135deg,#eef2ff,#f8faff);padding:0">""", unsafe_allow_html=True)
# Header banner
st.markdown("""<div style="background:linear-gradient(135deg,#4f46e5 0%,#7c3aed 100%;padding:1.5rem 2rem;display:flex;align-items:center;justify-content:space-between;margin-top:-60px;margin-bottom:1.5rem"><div>
<div style="font-size:1.6rem;font-weight:800;color:#fff">AI Career Path Recommender</div>
<div style="font-size:0.82rem;color:rgba(255,255,255,0.7);margin-top:4px">For 12th & UG Students • Tamil Nadu • Free & AI Powered</div>
</div>
<div style="font-size:3rem;opacity:0.3">🤖</div>
</div>""", unsafe_allow_html=True)

# Padding wrapper
st.markdown("""<div style="padding:0 1.5rem 1.5rem">""", unsafe_allow_html=True)

# Form section
st.markdown("""<div style="background:white;border-radius:14px;padding:1.5rem;margin-bottom:1.5rem;box-shadow:0 2px 8px rgba(0,0,0,0.06)">
<div style="font-size:1rem;font-weight:700;color:#1e293b;margin-bottom:1.2rem;display:flex;align-items:center;gap:8px">
<span style="background:#eef2ff;padding:4px 8px;border-radius:6px;font-size:1.1rem">👤</span> Enter Your Profile
</div>""", unsafe_allow_html=True)

col1, col2 = st.columns(2)
with col1:
    name     = st.text_input("Your Name", placeholder="e.g. Priyanga")
    stream   = st.selectbox("Stream", ["Science (Maths)", "Science (Bio)", "Commerce", "Arts"])
    marks    = st.slider("12th Marks (%)", 40, 100, 75)
    district = st.selectbox("District", ["Dharmapuri", "Chennai", "Coimbatore", "Madurai", "Salem", "Trichy", "Vellore", "Tirunelveli", "Other"])
with col2:
    interest   = st.selectbox("Main Interest", ["Technology", "Medicine", "Teaching", "Data & Analytics", "Government Jobs", "Business", "Law", "Design"])
    income     = st.selectbox("Family Income", ["Below 1L", "1L-3L", "3L-6L", "Above 6L"])
    study_mode = st.selectbox("Study Mode", ["Government College", "Private College", "Online", "Any"])
    hobbies    = st.text_input("Hobbies", placeholder="coding, reading...")

st.markdown("</div>", unsafe_allow_html=True)

get_roadmap = st.button("🚀 Get AI Career Recommendations")

st.markdown("</div>", unsafe_allow_html=True)
st.markdown("</div>", unsafe_allow_html=True)


# ── Results ───────────────────────────────────────────────────
if get_roadmap:
    if not name.strip():
        st.warning("Please enter your name!")
        st.stop()

    with st.spinner("Analyzing your profile with AI..."):
        s_enc   = le_stream.transform([stream])[0]
        i_enc   = le_interest.transform([interest])[0]
        inc_enc = le_income.transform([income])[0]
        X_input = np.array([[s_enc, marks, i_enc, inc_enc]])
        proba   = model.predict_proba(X_input)[0]
        top3_idx = np.argsort(proba)[::-1][:3]
        top3_careers = [(le_career.classes_[i], round(proba[i]*100, 1)) for i in top3_idx]
        predicted_career = top3_careers[0][0]
        info = CAREER_DATA.get(predicted_career, {})

        tamil_note = "Respond in Tamil language." if lang == "Tamil" else ""
        prompt = f"""You are a career counselor for Indian students. {tamil_note}
Student: {name}, {stream}, {marks}%, Interest: {interest}, Income: {income}, District: {district}
Predicted Career: {predicted_career}
Give: 1. Why this career suits (2 lines) 2. 5-year roadmap Year 1-5 3. Top 3 skills 4. Tamil motivational line"""

        ai_response = None
        if api_key and api_key.startswith("gsk_"):
            ai_response = call_groq(prompt, api_key)
            # ── Save to DB ────────────────────────────────────
            if student:
                try:
                    r1 = save_student_profile(
                        student["id"], stream, marks, interest,
                        income, study_mode, hobbies or "", lang
                    )
                    r2 = save_career_result(
                        student["id"],
                        top3_careers,
                        ai_response or "No AI roadmap.",
                        info.get("salary_start", ""),
                        info.get("salary_5yr", "")
                    )
                  
                except Exception as e:
                    st.error(f"❌ Error: {e}")

    st.markdown("""<div style="padding:0 1.5rem 1.5rem;background:#f8faff">""", unsafe_allow_html=True)

    # Top career matches + salary
    st.markdown("""<div style="display:grid;grid-template-columns:3fr 1.5fr;gap:1rem;margin-bottom:1rem">""", unsafe_allow_html=True)

    # Top career matches
    medals = ["🥇", "🥈", "🥉"]
    match_labels = ["Match #1", "Match #2", "Match #3"]
    colors = ["#4f46e5", "#7c3aed", "#a855f7"]

    col_matches, col_salary = st.columns([3, 1.5])

    with col_matches:
        st.markdown("""<div style="background:white;border-radius:14px;padding:1.2rem;box-shadow:0 2px 8px rgba(0,0,0,0.06)">
<div style="font-size:0.9rem;font-weight:700;color:#1e293b;margin-bottom:1rem;display:flex;align-items:center;gap:6px">
<span>🏆</span> Top Career Matches</div>""", unsafe_allow_html=True)

        m1, m2, m3 = st.columns(3)
        for idx, (col, (career, score)) in enumerate(zip([m1, m2, m3], top3_careers)):
            with col:
                st.markdown(f"""<div style="border:1.5px solid {'#4f46e5' if idx==0 else '#e2e8f0'};border-radius:10px;padding:0.9rem;background:{'#f5f3ff' if idx==0 else 'white'}">
<div style="font-size:0.65rem;color:#64748b;font-weight:600;margin-bottom:4px">{medals[idx]} {match_labels[idx]}</div>
<div style="font-size:0.82rem;font-weight:700;color:#1e293b;min-height:2.4rem;line-height:1.3;margin-bottom:8px">{career}</div>
<div style="display:flex;align-items:center;gap:4px;color:{'#4f46e5' if idx==0 else '#64748b'};font-size:0.72rem;font-weight:600;margin-bottom:6px">
<span style="color:#22c55e">↑</span> {score}% match</div>
<div style="height:4px;background:#e2e8f0;border-radius:2px;overflow:hidden">
<div style="height:100%;width:{score}%;background:{colors[idx]};border-radius:2px"></div>
</div></div>""", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

    with col_salary:
        st.markdown(f"""<div style="background:white;border-radius:14px;padding:1.2rem;box-shadow:0 2px 8px rgba(0,0,0,0.06);height:100%">
<div style="font-size:0.9rem;font-weight:700;color:#1e293b;margin-bottom:1rem;display:flex;align-items:center;gap:6px">
<span>💰</span> Salary Overview</div>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:0.5rem">
<div>
<div style="font-size:0.68rem;color:#64748b;margin-bottom:3px">Starting</div>
<div style="font-size:1.3rem;font-weight:800;color:#1e293b">₹{info.get('salary_start','')}</div>
</div>
<div>
<div style="font-size:0.68rem;color:#64748b;margin-bottom:3px">After 5 Years</div>
<div style="font-size:1.3rem;font-weight:800;color:#4f46e5">₹{info.get('salary_5yr','')}</div>
</div></div>
<div style="margin-top:0.8rem;font-size:0.68rem;color:#94a3b8;font-style:italic">* Salary ranges are approximate and may vary.</div>
</div>""", unsafe_allow_html=True)

    # About + Exams + Colleges
    col_about, col_exams, col_colleges = st.columns(3)

    with col_about:
        st.markdown(f"""<div style="background:white;border-radius:14px;padding:1.2rem;box-shadow:0 2px 8px rgba(0,0,0,0.06);margin-top:1rem">
<div style="font-size:0.9rem;font-weight:700;color:#1e293b;margin-bottom:0.8rem;display:flex;align-items:center;gap:6px">
<span>ℹ️</span> About Top Career</div>
<div style="font-size:0.85rem;font-weight:600;color:#4f46e5;margin-bottom:6px">{predicted_career}</div>
<div style="font-size:0.78rem;color:#64748b;line-height:1.6;margin-bottom:0.8rem">{info.get('about','')}</div>
{"<div style='background:#fff7e6;border:1px solid #fbbf24;border-radius:8px;padding:6px 10px;font-size:0.75rem;color:#92400e'>💡 Add Groq API key for AI roadmap!</div>" if not ai_response else ""}
</div>""", unsafe_allow_html=True)

    with col_exams:
        exams_html = "".join([f'<div style="display:flex;align-items:center;gap:6px;padding:5px 0;border-bottom:1px solid #f1f5f9"><span style="color:#22c55e;font-size:0.8rem">✅</span><span style="font-size:0.78rem;color:#374151">{e}</span></div>' for e in info.get("exams", [])])
        st.markdown(f"""<div style="background:white;border-radius:14px;padding:1.2rem;box-shadow:0 2px 8px rgba(0,0,0,0.06);margin-top:1rem">
<div style="font-size:0.9rem;font-weight:700;color:#1e293b;margin-bottom:0.8rem;display:flex;align-items:center;gap:6px">
<span>📋</span> Entrance Exams</div>
{exams_html}
<div style="margin-top:0.8rem"><button style="width:100%;padding:6px;background:#f1f5f9;border:1px solid #e2e8f0;border-radius:8px;font-size:0.75rem;color:#64748b;cursor:pointer">View Exam Details →</button></div>
</div>""", unsafe_allow_html=True)

    with col_colleges:
        colleges = info.get("colleges", [])
        ctypes   = info.get("college_types", ["Private"] * len(colleges))
        colleges_html = "".join([
            f'<div style="display:flex;align-items:center;justify-content:space-between;padding:5px 0;border-bottom:1px solid #f1f5f9">'
            f'<div style="display:flex;align-items:center;gap:6px"><span style="font-size:0.8rem">🏫</span><span style="font-size:0.78rem;color:#374151;font-weight:500">{c}</span></div>'
            f'<span style="background:{"#dcfce7" if t=="Government" else "#f3f4f6"};color:{"#166534" if t=="Government" else "#6b7280"};font-size:0.62rem;padding:2px 6px;border-radius:20px;font-weight:500">{t}</span>'
            f'</div>'
            for c, t in zip(colleges, ctypes)
        ])
        st.markdown(f"""<div style="background:white;border-radius:14px;padding:1.2rem;box-shadow:0 2px 8px rgba(0,0,0,0.06);margin-top:1rem">
<div style="font-size:0.9rem;font-weight:700;color:#1e293b;margin-bottom:0.8rem;display:flex;align-items:center;gap:6px">
<span>🏛️</span> Top Colleges</div>
{colleges_html}
<div style="margin-top:0.8rem"><button style="width:100%;padding:6px;background:#f1f5f9;border:1px solid #e2e8f0;border-radius:8px;font-size:0.75rem;color:#64748b;cursor:pointer">View All Colleges →</button></div>
</div>""", unsafe_allow_html=True)

    # Bottom tabs — AI Roadmap, Skills, Courses, Growth, Jobs
    st.markdown("""<div style="background:white;border-radius:14px;padding:1.2rem;box-shadow:0 2px 8px rgba(0,0,0,0.06);margin-top:1rem">""", unsafe_allow_html=True)

    tab1, tab2, tab3, tab4, tab5 = st.tabs(["🗺️ AI Roadmap", "🛠️ Skills Required", "📚 Best Courses", "📈 Career Growth", "💼 Job Roles"])

    with tab1:
        if ai_response:
            st.markdown(f"""<div style="font-size:0.85rem;color:#374151;line-height:1.8;padding:0.5rem">{ai_response.replace(chr(10),'<br>')}</div>""", unsafe_allow_html=True)
        else:
            st.markdown("""<div style="background:#fff7e6;border:1px solid #fbbf24;border-radius:8px;padding:1rem;text-align:center;color:#92400e;font-size:0.85rem">💡 Add your free Groq API key in the sidebar to generate a personalized AI roadmap!</div>""", unsafe_allow_html=True)

    with tab2:
        skills = info.get("skills", [])
        scols = st.columns(2)
        for i, skill in enumerate(skills):
            with scols[i % 2]:
                st.markdown(f"""<div style="background:#f5f3ff;border:1px solid #ddd6fe;border-radius:8px;padding:0.7rem 1rem;margin-bottom:0.5rem;font-size:0.82rem;color:#4f46e5;font-weight:500">⚡ {skill}</div>""", unsafe_allow_html=True)

    with tab3:
        courses = info.get("courses", [])
        for course in courses:
            st.markdown(f"""<div style="display:flex;align-items:center;gap:8px;padding:0.6rem;border-bottom:1px solid #f1f5f9"><span style="color:#4f46e5">📖</span><span style="font-size:0.82rem;color:#374151">{course}</span></div>""", unsafe_allow_html=True)

    with tab4:
        st.markdown(f"""<div style="padding:0.5rem">
<div style="font-size:0.85rem;color:#374151;margin-bottom:1rem">Career growth trajectory for <b>{predicted_career}</b>:</div>
<div style="display:flex;flex-direction:column;gap:0.5rem">
<div style="display:flex;align-items:center;gap:8px"><div style="background:#4f46e5;color:white;border-radius:6px;padding:3px 10px;font-size:0.72rem;font-weight:600;min-width:60px;text-align:center">Year 1-2</div><div style="font-size:0.8rem;color:#64748b">Entry level — ₹{info.get('salary_start','')} per year</div></div>
<div style="display:flex;align-items:center;gap:8px"><div style="background:#7c3aed;color:white;border-radius:6px;padding:3px 10px;font-size:0.72rem;font-weight:600;min-width:60px;text-align:center">Year 3-4</div><div style="font-size:0.8rem;color:#64748b">Mid level — 2x salary hike expected</div></div>
<div style="display:flex;align-items:center;gap:8px"><div style="background:#a855f7;color:white;border-radius:6px;padding:3px 10px;font-size:0.72rem;font-weight:600;min-width:60px;text-align:center">Year 5+</div><div style="font-size:0.8rem;color:#64748b">Senior level — ₹{info.get('salary_5yr','')} per year</div></div>
</div></div>""", unsafe_allow_html=True)

    with tab5:
        jobs = info.get("jobs", [])
        jcols = st.columns(2)
        for i, job in enumerate(jobs):
            with jcols[i % 2]:
                st.markdown(f"""<div style="background:#f0fdf4;border:1px solid #bbf7d0;border-radius:8px;padding:0.7rem 1rem;margin-bottom:0.5rem;font-size:0.82rem;color:#166534;font-weight:500">💼 {job}</div>""", unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)

    # Tamil message + Download
    tamil_messages = {
        "Data Scientist / ML Engineer": "Dharmapuri-la irundhu Data Scientist aagalam — poradhu vithaadha!",
        "Software Engineer": "Code panradhu oru kalaignan panra velai — nee sariyaan panra!",
        "Doctor / MBBS": "NEET-ku full prepare pannu — nee mudiyum!",
        "TNPSC / Government Job": "Government job = stable life — correct choice!",
        "Teacher / Professor": "Teacher aavadhu best profession — laksha students maathuvey!",
    }
    tamil_msg = tamil_messages.get(predicted_career, "Correct path-la irukka — success kaanum!")

    st.markdown(f"""<div style="background:linear-gradient(135deg,#f5f3ff,#ede9fe);border:1px solid #c4b5fd;border-radius:12px;padding:1rem 1.2rem;margin-top:1rem;display:flex;align-items:center;gap:10px">
<span style="font-size:1.2rem">🌟</span>
<div>
<div style="font-size:0.65rem;color:#7c3aed;font-weight:700;text-transform:uppercase;letter-spacing:0.06em;margin-bottom:2px">Motivational Message</div>
<div style="font-size:0.85rem;color:#4c1d95;font-weight:500">{tamil_msg}</div>
</div></div>""", unsafe_allow_html=True)

    st.markdown("<div style='margin-top:1rem'></div>", unsafe_allow_html=True)
    report = f"""CAREER REPORT — {name}
Stream: {stream} | Marks: {marks}% | Interest: {interest}
Top Career: {predicted_career} ({top3_careers[0][1]}% match)
Salary: ₹{info.get('salary_start','')} → ₹{info.get('salary_5yr','')}
Exams: {', '.join(info.get('exams',[]))}
Colleges: {', '.join(info.get('colleges',[]))}
"""
    st.download_button("📄 Download Career Report", data=report,
                       file_name=f"{name}_career_report.txt", mime="text/plain")

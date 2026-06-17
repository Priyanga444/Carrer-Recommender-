import streamlit as st
from backend.db_operations import register_student, login_student

st.set_page_config(
    page_title="Login | Career Recommender",
    page_icon="🎯",
    layout="wide"
)

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

html, body, [class*="css"]{
    font-family:'Inter',sans-serif !important;
}

.main .block-container{
    max-width:1250px !important;
    padding-top:0.5rem !important;
    padding-left:2rem !important;
    padding-right:2rem !important;
    padding-bottom:1rem !important;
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

[data-testid="stHeader"]{
    background:transparent;
}

.auth-header{
    background:#4F46E5;
    padding:2.5rem;
    border-radius:24px;
    text-align:center;
    color:white;
    margin-bottom:1rem;
}

.auth-header h2{
    margin:0;
    font-size:2.5rem;
    font-weight:700;
}

.auth-header p{
    margin-top:10px;
    opacity:0.9;
    font-size:1rem;
}

.stTabs [data-baseweb="tab"]{
    background:#F5F7FF;
    border-radius:12px;
    padding:12px 35px;
    font-weight:600;
    min-width:150px;
    justify-content:center;
}

.stTabs [aria-selected="true"]{
    background:#4F46E5 !important;
    color:white !important;
}

.stTextInput input{
    border-radius:10px !important;
}

.stButton > button{
    background:#4F46E5 !important;
    color:white !important;
    border:none !important;
    border-radius:10px !important;
    height:48px;
    font-weight:600;
    padding:0.25rem 1rem !important;
}

.stButton > button:hover{
    background:#4338CA !important;
}

</style>
""", unsafe_allow_html=True)

# HEADER

st.markdown("""
<div class="auth-header">
    <h2>🎯 Career Recommender</h2>
    <p>Login or Register to get your personalized AI Career Roadmap</p>
</div>
""", unsafe_allow_html=True)

# CHECK LOGIN

if "student" in st.session_state and st.session_state.student:
    st.success(
        f"✅ Logged in as {st.session_state.student['name']}"
    )

    if st.button("Logout"):
        st.session_state.student = None
        st.rerun()

    st.stop()

# TABS

tab1, tab2 = st.tabs(["🔐 Login", "📝 Register"])

# LOGIN TAB

with tab1:

    st.markdown('<div class="form-card">', unsafe_allow_html=True)

    st.subheader("Welcome Back")

    email_l = st.text_input(
        "Email",
        key="login_email",
        placeholder="your@email.com"
    )

    pass_l = st.text_input(
        "Password",
        type="password",
        key="login_pass"
    )

    if st.button("Login", key="btn_login"):

        if not email_l or not pass_l:
            st.warning("⚠️ Fill in all fields!")

        else:
            ok, result = login_student(email_l, pass_l)

            if ok:
                st.session_state.student = result

                st.success(
                    f"✅ Welcome {result['name']}!"
                )

                st.balloons()

                st.switch_page("pages/Career_Recommender.py")
                

            else:
                st.error(f"❌ {result}")

    st.markdown('</div>', unsafe_allow_html=True)

# REGISTER TAB

with tab2:

    st.markdown('<div class="form-card">', unsafe_allow_html=True)

    st.subheader("Create Your Account")

    col1, col2 = st.columns(2)

    with col1:
        r_name = st.text_input(
            "Full Name *",
            key="r_name"
        )

        r_email = st.text_input(
            "Email *",
            key="r_email"
        )

        r_password = st.text_input(
            "Password *",
            type="password",
            key="r_password"
        )

    with col2:
        r_confirm = st.text_input(
            "Confirm Password *",
            type="password",
            key="r_confirm"
        )

        r_phone = st.text_input(
            "Phone (Optional)",
            key="r_phone"
        )

        r_district = st.text_input(
            "District",
            key="r_district"
        )

    if st.button(
        "Create Account",
        key="btn_register"
    ):

        if not r_name or not r_email or not r_password:

            st.warning(
                "⚠️ Fill all required fields!"
            )

        elif (
            "@" not in r_email
            or "." not in r_email.split("@")[-1]
        ):

            st.error(
                "❌ Enter a valid email!"
            )

        elif (
            r_phone
            and not r_phone.strip().isdigit()
        ):

            st.error(
                "❌ Phone number should contain numbers only!"
            )

        elif (
            r_phone
            and len(r_phone.strip()) != 10
        ):

            st.error(
                "❌ Phone number must be exactly 10 digits!"
            )

        elif len(r_name.strip()) < 2:

            st.error(
                "❌ Please enter a valid name!"
            )

        elif len(r_password) < 6:

            st.warning(
                "⚠️ Password must be at least 6 characters!"
            )

        elif r_password != r_confirm:

            st.error(
                "❌ Passwords do not match!"
            )

        else:

            ok, result = register_student(
                r_name,
                r_email,
                r_password,
                r_phone,
                r_district
            )

            if ok:

                st.session_state.student = {
                    "id": result,
                    "name": r_name,
                    "email": r_email,
                    "district": r_district
                }

                st.success(
                    "🎉 Account created successfully!"
                )

                st.balloons()

                st.switch_page(
                    "pages/Career_Recommender.py"
                )

            else:

                st.error(f"❌ {result}")

    st.markdown('</div>', unsafe_allow_html=True)
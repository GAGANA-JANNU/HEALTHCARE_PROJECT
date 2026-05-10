import streamlit as st
import requests
import pandas as pd
import plotly.express as px
import random

API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="AI Healthcare Monitoring Agent",
    page_icon="🏥",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg,#e0f2fe,#f8fafc);
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg,#0f172a,#1e293b);
}

[data-testid="stSidebar"] * {
    color: white;
}

.title {
    font-size: 45px;
    font-weight: bold;
    color: #0f172a;
    text-align: center;
}

.subtitle {
    text-align: center;
    color: #475569;
    margin-bottom: 25px;
}

.login-card {
    background: white;
    padding: 35px;
    border-radius: 25px;
    box-shadow: 0px 4px 25px rgba(0,0,0,0.10);
}

.main-title {
    font-size: 42px;
    font-weight: bold;
    color: #0f766e;
}
</style>
""", unsafe_allow_html=True)


def backend_error():
    st.error("Backend not running. Run first: python -m uvicorn backend.main:app")


# ---------------- LOGIN + REGISTER ----------------

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "users" not in st.session_state:
    st.session_state.users = {
        "patient": "1234",
        "doctor": "admin",
        "caregiver": "care123"
    }

if not st.session_state.logged_in:

    left, center, right = st.columns([1, 2, 1])

    with center:
        st.markdown('<div class="login-card">', unsafe_allow_html=True)

        st.markdown('<p class="title">🏥 AI Healthcare Monitoring</p>', unsafe_allow_html=True)
        st.markdown('<p class="subtitle">Smart Health Monitoring System</p>', unsafe_allow_html=True)

        tab1, tab2 = st.tabs(["🔐 Login", "📝 Register"])

        with tab1:
            st.subheader("Login Account")

            role = st.selectbox("Select Role", ["Patient", "Doctor", "Caregiver"])
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")
            st.checkbox("Remember Me")

            if st.button("Login", use_container_width=True):
                if username in st.session_state.users and st.session_state.users[username] == password:
                    st.session_state.logged_in = True
                    st.session_state.role = role
                    st.session_state.username = username
                    st.success(f"Welcome {role}")
                    st.balloons()
                    st.rerun()
                else:
                    st.error("Invalid username or password")

            st.info("Demo Login: patient / 1234")

        with tab2:
            st.subheader("Create New Account")

            new_role = st.selectbox(
                "Choose Role",
                ["Patient", "Doctor", "Caregiver"],
                key="register_role"
            )

            new_user = st.text_input("Create Username")
            new_pass = st.text_input("Create Password", type="password")
            confirm_pass = st.text_input("Confirm Password", type="password")
            age = st.number_input("Age", 1, 120, 20)
            gender = st.selectbox("Gender", ["Female", "Male", "Other"])

            if st.button("Register", use_container_width=True):
                if new_user.strip() == "" or new_pass.strip() == "":
                    st.warning("Please fill all fields")
                elif new_pass != confirm_pass:
                    st.error("Passwords do not match")
                elif new_user in st.session_state.users:
                    st.error("Username already exists")
                else:
                    st.session_state.users[new_user] = new_pass
                    st.success("Registration successful. Now login.")
                    st.balloons()

        st.markdown('</div>', unsafe_allow_html=True)

    st.stop()


# ---------------- SIDEBAR ----------------

st.sidebar.title("🏥 Healthcare App")
st.sidebar.success(f"User: {st.session_state.username}")
st.sidebar.info(f"Role: {st.session_state.role}")

page = st.sidebar.radio(
    "Menu",
    [
        "Home",
        "Dashboard",
        "Medication Tracker",
        "Health Goals",
        "Water Tracker",
        "Medical Lookup",
        "Export Reports"
    ]
)

if st.sidebar.button("Logout"):
    st.session_state.logged_in = False
    st.rerun()

st.sidebar.warning("Emergency India: 108")


# ---------------- HOME ----------------

if page == "Home":

    st.markdown('<p class="main-title">🏥 AI Healthcare Monitoring Agent</p>', unsafe_allow_html=True)

    st.warning(
        "Disclaimer: This app is for educational purposes only. "
        "It does not replace professional medical advice."
    )

    col1, col2, col3 = st.columns(3)
    col1.info("📊 Health Dashboard")
    col2.info("💊 Medication Tracker")
    col3.info("🎯 Health Goals")

    col4, col5, col6 = st.columns(3)
    col4.info("💧 Water Tracker")
    col5.info("🔎 Medical Lookup")
    col6.info("📤 Export Reports")

    st.subheader("🚨 Emergency Contacts")

    e1, e2, e3 = st.columns(3)
    e1.error("🚑 Ambulance: 108")
    e2.error("🆘 National Emergency: 112")
    e3.error("👩 Women Helpline: 1091")


# ---------------- DASHBOARD ----------------

elif page == "Dashboard":

    st.title("📊 Health Dashboard")

    with st.form("health_form"):
        col1, col2, col3 = st.columns(3)

        with col1:
            name = st.text_input("Name", st.session_state.username)
            age = st.number_input("Age", 1, 120, 20)
            weight = st.number_input("Weight kg", 20.0, 200.0, 55.0)

        with col2:
            height = st.number_input("Height cm", 80.0, 220.0, 160.0)
            bp = st.text_input("Blood Pressure", "120/80")
            sugar = st.number_input("Sugar Level", 40.0, 400.0, 100.0)

        with col3:
            heart_rate = st.number_input("Heart Rate", 40, 200, 75)
            sleep = st.number_input("Sleep Hours", 0.0, 24.0, 7.0)
            steps = st.number_input("Steps", 0, 100000, 5000)

        submit = st.form_submit_button("Save Health Data")

    if submit:
        data = {
            "name": name,
            "age": age,
            "weight": weight,
            "height": height,
            "bp": bp,
            "sugar": sugar,
            "heart_rate": heart_rate,
            "sleep": sleep,
            "steps": steps
        }

        try:
            res = requests.post(f"{API_URL}/health", json=data)
            st.success("Health data saved successfully")
            st.info(f"Your BMI is {res.json()['bmi']}")
            st.balloons()
        except Exception:
            backend_error()

    st.subheader("Health Records")

    try:
        with st.spinner("Loading healthcare analytics..."):
            rows = requests.get(f"{API_URL}/health").json()

        if rows:
            df = pd.DataFrame(rows)
            st.dataframe(df, use_container_width=True)

            latest = df.iloc[-1]

            c1, c2, c3, c4 = st.columns(4)
            c1.metric("BMI", latest["bmi"])
            c2.metric("BP", latest["bp"])
            c3.metric("Sugar", latest["sugar"])
            c4.metric("Steps", latest["steps"])

            score = 100

            if latest["bmi"] > 25:
                score -= 10
            if latest["sugar"] > 140:
                score -= 20
            if latest["steps"] < 3000:
                score -= 15
            if latest["sleep"] < 6:
                score -= 10

            st.subheader("🩺 Overall Health Score")
            st.metric("Health Score", f"{score}/100")
            st.progress(score / 100)

            tips = [
                "Walk at least 6000 steps daily",
                "Drink enough water",
                "Sleep 7-8 hours daily",
                "Avoid excess sugar",
                "Exercise regularly",
                "Check BP weekly"
            ]

            st.subheader("🤖 AI Health Tip")
            st.success(random.choice(tips))

            fig = px.line(df, x="id", y="bmi", title="BMI Progress", markers=True)
            st.plotly_chart(fig, use_container_width=True)

            fig2 = px.bar(df, x="id", y="steps", title="Steps Progress")
            st.plotly_chart(fig2, use_container_width=True)

            fig3 = px.line(df, x="id", y="heart_rate", title="Heart Rate Trend", markers=True)
            st.plotly_chart(fig3, use_container_width=True)

        else:
            st.info("No records found")

    except Exception:
        backend_error()


# ---------------- MEDICATION ----------------

elif page == "Medication Tracker":

    st.title("💊 Medication Tracker")

    with st.form("med_form"):
        medicine = st.text_input("Medicine Name", "Paracetamol")
        dosage = st.text_input("Dosage", "500 mg")
        time = st.time_input("Reminder Time")
        status = st.selectbox("Status", ["Pending", "Taken", "Missed"])
        submit = st.form_submit_button("Add Medication")

    if submit:
        data = {
            "medicine": medicine,
            "dosage": dosage,
            "time": str(time),
            "status": status
        }

        try:
            requests.post(f"{API_URL}/medication", json=data)
            st.success("Medication saved successfully")
            st.balloons()
        except Exception:
            backend_error()

    try:
        rows = requests.get(f"{API_URL}/medication").json()

        if rows:
            df = pd.DataFrame(rows)
            st.dataframe(df, use_container_width=True)

            total = len(df)
            taken = len(df[df["status"] == "Taken"])
            missed = len(df[df["status"] == "Missed"])
            adherence = round((taken / total) * 100, 2)

            c1, c2, c3 = st.columns(3)
            c1.metric("Total Medicines", total)
            c2.metric("Missed Doses", missed)
            c3.metric("Adherence", f"{adherence}%")

            st.progress(adherence / 100)

        else:
            st.info("No medication records found")

    except Exception:
        backend_error()


# ---------------- GOALS ----------------

elif page == "Health Goals":

    st.title("🎯 Health Goals")

    with st.form("goal_form"):
        goal = st.text_input("Goal", "Daily Steps")
        target = st.number_input("Target", 1, 100000, 10000)
        progress = st.number_input("Progress", 0, 100000, 3000)
        submit = st.form_submit_button("Save Goal")

    if submit:
        data = {
            "goal": goal,
            "target": target,
            "progress": progress
        }

        try:
            requests.post(f"{API_URL}/goals", json=data)
            st.success("Goal saved successfully")
        except Exception:
            backend_error()

    try:
        rows = requests.get(f"{API_URL}/goals").json()

        if rows:
            df = pd.DataFrame(rows)
            st.dataframe(df, use_container_width=True)

            for _, row in df.iterrows():
                percent = min(row["progress"] / row["target"], 1.0)
                st.write(f"**{row['goal']}** - {round(percent * 100, 2)}%")
                st.progress(percent)

        else:
            st.info("No goals found")

    except Exception:
        backend_error()


# ---------------- WATER TRACKER ----------------

elif page == "Water Tracker":

    st.title("💧 Water Intake Tracker")

    glasses = st.slider("Glasses of water today", 0, 20, 6)

    st.metric("Today's Water Intake", f"{glasses} glasses")

    progress = min(glasses / 8, 1.0)
    st.progress(progress)

    if glasses >= 8:
        st.success("Daily hydration goal achieved")
        st.balloons()
    else:
        st.warning("Drink more water to reach your daily hydration goal")


# ---------------- MEDICAL LOOKUP ----------------

elif page == "Medical Lookup":

    st.title("🔎 Medical Information Lookup")

    topic = st.selectbox("Choose Topic", ["diabetes", "bp", "bmi", "fever"])

    if st.button("Search"):
        try:
            data = requests.get(f"{API_URL}/medical-info/{topic}").json()

            st.subheader(topic.upper())
            st.write(data["summary"])
            st.info(f"Reliable Source: {data['source']}")

        except Exception:
            backend_error()


# ---------------- EXPORT REPORTS ----------------

elif page == "Export Reports":

    st.title("📤 Export Reports")

    try:
        health = requests.get(f"{API_URL}/health").json()
        meds = requests.get(f"{API_URL}/medication").json()
        goals = requests.get(f"{API_URL}/goals").json()

        if health:
            health_df = pd.DataFrame(health)

            st.subheader("📄 Latest Health Summary")
            latest = health[-1]
            st.write(f"Patient Name: {latest['name']}")
            st.write(f"BMI: {latest['bmi']}")
            st.write(f"Blood Pressure: {latest['bp']}")
            st.write(f"Sugar Level: {latest['sugar']}")

            st.download_button(
                "Download Health CSV",
                health_df.to_csv(index=False),
                "health_report.csv",
                "text/csv"
            )

        if meds:
            meds_df = pd.DataFrame(meds)
            st.download_button(
                "Download Medication CSV",
                meds_df.to_csv(index=False),
                "medication_history.csv",
                "text/csv"
            )

        if goals:
            goals_df = pd.DataFrame(goals)
            st.download_button(
                "Download Goals CSV",
                goals_df.to_csv(index=False),
                "goals.csv",
                "text/csv"
            )

        if not health and not meds and not goals:
            st.info("No data available to export")

    except Exception:
        backend_error()


st.markdown("---")
st.caption("AI Healthcare Monitoring Agent • Streamlit + FastAPI • Indian Healthcare Mini Project")
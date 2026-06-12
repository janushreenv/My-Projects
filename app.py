import streamlit as st
import pandas as pd
import json
import os

# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="Student Performance Prediction System",
    page_icon="🎓",
    layout="wide"
)

# =========================================================
# CUSTOM STYLE
# =========================================================

st.markdown("""
<style>

.stApp{
    background-color:#f4f6f9;
}

.title{
    text-align:center;
    font-size:45px;
    color:#003366;
    font-weight:bold;
}

.card{
    background:white;
    padding:20px;
    border-radius:15px;
    box-shadow:0px 0px 10px gray;
    margin-bottom:20px;
}

.section{
    color:#003366;
    font-size:30px;
    font-weight:bold;
}

.footer{
    text-align:center;
    color:black;
    margin-top:40px;
}

</style>
""", unsafe_allow_html=True)

# =========================================================
# TITLE
# =========================================================

st.markdown(
    "<div class='title'>🎓 Student Performance Prediction System</div>",
    unsafe_allow_html=True
)

# =========================================================
# USER FILE
# =========================================================

USER_FILE = "users.json"

# =========================================================
# CREATE USER FILE
# =========================================================

if not os.path.exists(USER_FILE):

    with open(USER_FILE, "w") as f:
        json.dump({}, f)

# =========================================================
# SIGNUP FUNCTION
# =========================================================

def signup(username, password):

    with open(USER_FILE, "r") as f:
        users = json.load(f)

    users[username] = password

    with open(USER_FILE, "w") as f:
        json.dump(users, f)

# =========================================================
# LOGIN FUNCTION
# =========================================================

def login(username, password):

    with open(USER_FILE, "r") as f:
        users = json.load(f)

    if username in users:

        if users[username] == password:
            return True

    return False

# ======================================================
# SIDEBAR STYLE
# ======================================================

st.markdown("""
<style>

/* Sidebar Background */

[data-testid="stSidebar"]{
    background-color:#003366;
}

/* Sidebar Title */

.sidebar-title{
    color:white;
    font-size:28px;
    font-weight:bold;
    text-align:center;
    margin-bottom:40px;
}

/* Selectbox Label */

.css-1d391kg label{
    color:white !important;
    font-size:18px !important;
    font-weight:bold;
}

/* Dropdown Box */

div[data-baseweb="select"]{
    background-color:white !important;
    border-radius:10px !important;
    font-size:18px !important;
}

</style>
""", unsafe_allow_html=True)

# ======================================================
# SIDEBAR TITLE
# ======================================================

st.sidebar.markdown(
    "<div class='sidebar-title'>🎓 Student Menu</div>",
    unsafe_allow_html=True
)

# =========================================================
# SIDEBAR MENU
# =========================================================
st.markdown("""
<style>

/* Select Option Label Font Size */

label[data-testid="stWidgetLabel"] p{
    font-size:28px !important;
    font-weight:bold !important;
    color:white !important;
}

</style>
""", unsafe_allow_html=True)

menu = st.sidebar.selectbox(
    "Select Option",
    ["Home", "Signup", "Login"]
)

# =========================================================
# HOME PAGE
# =========================================================

if menu == "Home":

    st.markdown("""
<div style="
background-color:#dbeafe;
padding:55px;
border-radius:35px;
box-shadow:0px 0px 10px gray;
margin-bottom:30px;
">

<h2 style="color:#003366;">
📚 Project Overview
</h2>

<p style="
font-size:38px;
color:#003366;
">
This project predicts student academic performance
using Python, Data Analytics, Machine Learning concepts,
Streamlit Website and Power BI Dashboard.
</p>

<ul style="
font-size:27px;
color:#111111;
line-height:2;
">
    <li>📊 Performance Prediction</li>
    <li>📈 Dashboard Analytics</li>
    <li>📘 Suggestions for Improvement</li>
    <li>🕒 Timetable Recommendation</li>
    <li>🌐 Website Integration</li>
    <li>📂 Excel File Processing</li>
</ul>

</div>
""", unsafe_allow_html=True)


# =========================================================
# SIGNUP PAGE
# =========================================================

elif menu == "Signup":

    st.markdown("""
    <style>

    /* Username, Password, Confirm Password Labels */
    label[data-testid="stWidgetLabel"] p{
        color:#000080 !important;
        font-size:20px !important;
        font-weight:bold !important;
    }

    /* Input Box */
    .stTextInput input{
        background-color:#ffffff !important;
        color:#000000 !important;
        border:2px solid #003366 !important;
        border-radius:8px !important;
    }

    </style>
    """, unsafe_allow_html=True)

    st.markdown(
        "<div class='section'>📝 Create Account</div>",
        unsafe_allow_html=True
    )

    new_user = st.text_input("Username")

    new_pass = st.text_input(
        "Password",
        type="password"
    )

    confirm_pass = st.text_input(
        "Confirm Password",
        type="password"
    )

    if st.button("Signup"):

        if new_pass == confirm_pass:

            signup(new_user, new_pass)

            st.success("✅ Account Created Successfully")

        else:

            st.error("❌ Passwords Do Not Match")

# =========================================================
# LOGIN PAGE
# =========================================================

elif menu == "Login":

    st.markdown("""
    <style>

     /* Username, Password, Confirm Password Labels */
    label[data-testid="stWidgetLabel"] p{
        color:#000080 !important;
        font-size:20px !important;
        font-weight:bold !important;
    }

    /* Input Box */
    .stTextInput input{
        background-color:#ffffff !important;
        color:#000000 !important;
        border:2px solid #003366 !important;
        border-radius:8px !important;
    }

    </style>
    """, unsafe_allow_html=True)

    st.markdown(
        "<div class='section'>🔐 Login</div>",
        unsafe_allow_html=True
    )

    username = st.text_input("Username")

    password = st.text_input(
        "Password",
        type="password"
    )

    if st.button("Login"):

        if login(username, password):
            st.success("✅ Login Successful")

        else:
            st.error("❌ Invalid Username or Password")

            # =================================================
            # LOAD OUTPUT FILE
            # =================================================

            FILE_PATH = OUTPUT_PATH = r"C:\Users\JANU\Desktop\main project - Copy\output\updated_student_report.xlsx"

            if os.path.exists(FILE_PATH):

                df = pd.read_excel(FILE_PATH)

                # ---------------------------------------------
                # CLEAN COLUMNS
                # ---------------------------------------------

                df.columns = df.columns.str.strip()

                # ---------------------------------------------
                # STUDENT TABLE
                # ---------------------------------------------

                st.markdown(
                    "<div class='section'>📊 Student Data</div>",
                    unsafe_allow_html=True
                )

                st.dataframe(
                    df,
                    use_container_width=True
                )

                # ---------------------------------------------
                # METRICS
                # ---------------------------------------------

                total_students = len(df)

                pass_students = len(
                    df[df["Percentage"] >= 50]
                )

                fail_students = len(
                    df[df["Percentage"] < 50]
                )

                avg_percentage = round(
                    df["Percentage"].mean(),
                    2
                )

                st.markdown(
                    "<div class='section'>📌 Overall Outcome</div>",
                    unsafe_allow_html=True
                )

                col1, col2, col3, col4 = st.columns(4)

                with col1:
                    st.metric(
                        "Total Students",
                        total_students
                    )

                with col2:
                    st.metric(
                        "Pass Students",
                        pass_students
                    )

                with col3:
                    st.metric(
                        "Fail Students",
                        fail_students
                    )

                with col4:
                    st.metric(
                        "Average %",
                        avg_percentage
                    )

                # ---------------------------------------------
                # PERFORMANCE RESULT
                # ---------------------------------------------

                if avg_percentage >= 75:

                    st.success(
                        "Overall Institution Performance is Excellent 🎉"
                    )

                elif avg_percentage >= 60:

                    st.info(
                        "Overall Institution Performance is Good 📘"
                    )

                elif avg_percentage >= 50:

                    st.warning(
                        "Overall Institution Performance is Average ⚠️"
                    )

                else:

                    st.error(
                        "Overall Institution Performance is Poor ❌"
                    )

                # ---------------------------------------------
                # CHARTS
                # ---------------------------------------------

                st.markdown(
                    "<div class='section'>📈 Dashboard Analytics</div>",
                    unsafe_allow_html=True
                )

                chart1, chart2 = st.columns(2)

                with chart1:

                    st.subheader(
                        "Performance Distribution"
                    )

                    st.bar_chart(
                        df["Performance"].value_counts()
                    )

                with chart2:

                    st.subheader(
                        "Percentage Analysis"
                    )

                    st.line_chart(
                        df["Percentage"]
                    )

                # ---------------------------------------------
                # TOPPER
                # ---------------------------------------------

                topper = df.loc[
                    df["Percentage"].idxmax()
                ]

                st.markdown(
                    "<div class='section'>🏆 Topper Details</div>",
                    unsafe_allow_html=True
                )

                st.success(
                    f"""
                    Student ID : {topper['Student_ID']}

                    Percentage : {topper['Percentage']}%

                    Performance : {topper['Performance']}
                    """
                )

                # ---------------------------------------------
                # IMPROVEMENT TIPS
                # ---------------------------------------------

                st.markdown(
                    "<div class='section'>🚀 Improvement Suggestions</div>",
                    unsafe_allow_html=True
                )

                tips = [
                    "✔️ Follow daily study timetable",
                    "✔️ Revise subjects regularly",
                    "✔️ Reduce excessive internet usage",
                    "✔️ Practice previous question papers",
                    "✔️ Improve time management",
                    "✔️ Attend classes regularly",
                    "✔️ Take weekly self tests"
                ]

                for tip in tips:
                    st.write(tip)

                # ---------------------------------------------
                # DOWNLOAD BUTTON
                # ---------------------------------------------

                csv = df.to_csv(index=False)

                st.download_button(
                    label="📥 Download Report",
                    data=csv,
                    file_name="student_report.csv",
                    mime="text/csv"
                )

                # ---------------------------------------------
                # POWER BI DASHBOARD
                # ---------------------------------------------

        st.markdown("""
<div style="
background-color:#dbeafe;
padding:25px;
border-radius:15px;
box-shadow:0px 0px 10px gray;
margin-bottom:20px;
">

<h2 style="color:#003366;">
📚 Project Overview
</h2>

<p style="
font-size:28px;
color:#222222;
">
This project predicts student academic performance
using Python, Data Analytics, Machine Learning concepts,
Streamlit Website and Power BI Dashboard.
</p>

<ul style="
font-size:37px;
color:#111111;
line-height:2;
">
    <li>📊 Performance Prediction</li>
    <li>📈 Dashboard Analytics</li>
    <li>📘 Suggestions for Improvement</li>
    <li>🕒 Timetable Recommendation</li>
    <li>🌐 Website Integration</li>
    <li>📂 Excel File Processing</li>
</ul>

</div>
""", unsafe_allow_html=True)

# =========================================================
# FOOTER
# =========================================================

st.markdown("""
<div class='footer'>
Developed using Python, Streamlit and Power BI
</div>
""", unsafe_allow_html=True)
# ---------------------------------------------
# POWER BI DASHBOARD
# ---------------------------------------------

st.markdown(
    "<div class='section'>📊 Power BI Dashboard</div>",
    unsafe_allow_html=True
)

# POWER BI LINK

POWER_BI_URL = "https://app.powerbi.com/groups/me/reports/9129b024-9c48-44b9-9c97-28b7e3713656/d43ec88b892e795cc2e4?experience=power-bi"

# BUTTON TO OPEN DASHBOARD

st.link_button(
    "🔗 Open Power BI Dashboard",
    POWER_BI_URL
)

# EMBED DASHBOARD INSIDE WEBSITE

st.components.v1.iframe(
    POWER_BI_URL,
    height=650,
    width=1200
)


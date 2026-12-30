
import streamlit as st
import requests
import streamlit.components.v1 as components
import html

API_URL = "http://127.0.0.1:8000"


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="AI Career Navigator",
    page_icon="🚀",
    layout="wide"
)


# ==========================================
# LOAD CUSTOM CSS
# ==========================================

def load_css():

    with open("frontend/style.css", "r", encoding="utf-8") as file:
        custom_css = file.read()

    navigation_css = """
    /* CareerAI sidebar navigation */

    section[data-testid="stSidebar"] div[data-testid="stButton"] > button {
        min-height: 52px;
        border-radius: 12px;
        justify-content: flex-start;
        text-align: left;
        font-weight: 600;
        padding: 0.65rem 1rem;
        transition: all 0.2s ease;
    }

    section[data-testid="stSidebar"] div[data-testid="stButton"] > button[kind="primary"] {
        background: linear-gradient(110deg, #6D3BEA, #5145D8);
        color: #FFFFFF;
        border: 1px solid #9272F5;
        box-shadow: 0 5px 16px rgba(109, 59, 234, 0.22);
    }

    section[data-testid="stSidebar"] div[data-testid="stButton"] > button[kind="secondary"] {
        background: #191827;
        color: #D8D4E8;
        border: 1px solid #302B43;
    }

    section[data-testid="stSidebar"] div[data-testid="stButton"] > button[kind="secondary"]:hover {
        background: #252039;
        color: #FFFFFF;
        border-color: #7656C9;
    }
    """

    st.markdown(
        f"""
        <style>
        {custom_css}

        {navigation_css}
        </style>
        """,
        unsafe_allow_html=True
    )


load_css()


# ==========================================
# CIRCULAR COMPATIBILITY SCORE
# ==========================================

def render_score_gauge(score):

    score = max(0, min(100, float(score)))

    circumference = 2 * 3.14159 * 48
    offset = circumference * (1 - score / 100)

    gauge_html = f"""
    <div style="
        background: #201B38;
        border: 1px solid #51417A;
        border-radius: 18px;
        padding: 15px;
        text-align: center;
        font-family: Arial, sans-serif;
    ">

        <div style="
            color: #B8A6F5;
            font-size: 13px;
            font-weight: bold;
            letter-spacing: 1.5px;
        ">
            RESUME COMPATIBILITY
        </div>

        <svg width="180" height="180" viewBox="0 0 120 120">

            <circle
                cx="60"
                cy="60"
                r="48"
                fill="none"
                stroke="#34304A"
                stroke-width="9"
            />

            <circle
                cx="60"
                cy="60"
                r="48"
                fill="none"
                stroke="#A78BFA"
                stroke-width="9"
                stroke-linecap="round"
                stroke-dasharray="{circumference}"
                stroke-dashoffset="{offset}"
                transform="rotate(-90 60 60)"
            />

            <text
                x="60"
                y="57"
                text-anchor="middle"
                fill="white"
                font-size="25"
                font-weight="bold"
            >
                {score:.0f}%
            </text>

            <text
                x="60"
                y="73"
                text-anchor="middle"
                fill="#A1A1B5"
                font-size="7"
            >
                MATCH SCORE
            </text>

        </svg>

        <div style="
            color: #A1A1B5;
            font-size: 12px;
        ">
            Keyword-based skill coverage
        </div>

    </div>
    """

    components.html(
        gauge_html,
        height=260,
        scrolling=False
    )


# ==========================================
# SKILL BADGES
# ==========================================

def render_skill_badges(skills, badge_type="matched"):

    if not skills:
        return

    if badge_type == "matched":

        background = "rgba(34, 197, 94, 0.12)"
        color = "#86EFAC"
        border = "rgba(34, 197, 94, 0.4)"
        symbol = "✓"

    else:

        background = "rgba(245, 158, 11, 0.12)"
        color = "#FCD34D"
        border = "rgba(245, 158, 11, 0.4)"
        symbol = "!"

    badges_html = """
    <html>
    <body style="
        margin: 0;
        padding: 8px 2px;
        background: transparent;
        font-family: Arial, sans-serif;
    ">
        <div style="
            display: flex;
            flex-wrap: wrap;
            gap: 10px;
            align-items: flex-start;
        ">
    """

    for skill in skills:

        safe_skill = html.escape(str(skill))

        badges_html += f"""
            <span style="
                display: inline-block;
                background: {background};
                color: {color};
                border: 1px solid {border};
                border-radius: 20px;
                padding: 8px 15px;
                font-size: 13px;
                font-weight: 600;
                white-space: nowrap;
            ">
                {symbol} {safe_skill}
            </span>
        """

    badges_html += """
        </div>
    </body>
    </html>
    """

    # Estimate the number of rows for the component height.
    estimated_rows = (len(skills) + 2) // 3

    components.html(
        badges_html,
        height=max(65, estimated_rows * 48 + 20),
        scrolling=False
    )


# ==========================================
# SESSION STATE
# ==========================================

defaults = {
    "resume_uploaded": False,
    "chat_history": [],
    "uploaded_resume_name": None,
    "resume_text": "",
    "job_description": "",
    "analysis_result": None,
    "upload_success": False,
    "active_page": "Career Dashboard"
}

for key, value in defaults.items():

    if key not in st.session_state:

        st.session_state[key] = value


# ==========================================
# SIDEBAR NAVIGATION
# ==========================================

st.sidebar.markdown("""
<div class="sidebar-brand">
    <h2>✦ CareerAI</h2>
    <p>YOUR PERSONAL CAREER COPILOT</p>
</div>
""", unsafe_allow_html=True)

st.sidebar.markdown("---")

if st.sidebar.button(
    "◈  Career Dashboard",
    key="nav_dashboard",
    type=("primary" if st.session_state.active_page == "Career Dashboard" else "secondary"),
    use_container_width=True
):
    st.session_state.active_page = "Career Dashboard"
    st.rerun()

if st.sidebar.button(
    "✧  AI Career Assistant",
    key="nav_assistant",
    type=("primary" if st.session_state.active_page == "AI Career Assistant" else "secondary"),
    use_container_width=True
):
    st.session_state.active_page = "AI Career Assistant"
    st.rerun()

page = st.session_state.active_page

st.sidebar.markdown("---")

st.sidebar.markdown("### Resume Status")

if st.session_state.resume_uploaded:

    st.sidebar.success("Resume uploaded")

    st.sidebar.caption(
        st.session_state.uploaded_resume_name
    )

else:

    st.sidebar.warning("Resume not uploaded")

st.sidebar.markdown("---")

st.sidebar.caption(
    "Powered by FastAPI • RAG • Gemini AI"
)


# ==========================================
# MAIN APPLICATION HEADER
# ==========================================

st.markdown("""
<div class="main-header">
    <h1>AI Career Navigator</h1>
    <p>Your AI-powered career intelligence platform</p>
</div>
""", unsafe_allow_html=True)


# ==========================================
# UPLOAD SUCCESS NOTIFICATION
# ==========================================

if st.session_state.upload_success:

    st.success("Resume uploaded successfully!")

    st.session_state.upload_success = False


# ==========================================
# PAGE 1: CAREER DASHBOARD
# ==========================================

if page == "Career Dashboard":

    st.markdown("## Career Dashboard")

    st.markdown(
        "Upload your resume and job description to discover "
        "how well your skills match your target role."
    )

    st.markdown("---")

    col1, col2 = st.columns(2, gap="large")


    # ======================================
    # RESUME UPLOAD
    # ======================================

    with col1:

        st.markdown("### 📄 Resume Upload")

        st.markdown(
            "Upload your latest resume in PDF format."
        )

        uploaded_file = st.file_uploader(
            "Choose your resume",
            type=["pdf"],
            key="resume_file"
        )

        if st.button(
            "Upload Resume",
            use_container_width=True
        ):

            if uploaded_file is None:

                st.warning("Please select a PDF file.")

            else:

                try:

                    files = {
                        "file": (
                            uploaded_file.name,
                            uploaded_file.getvalue(),
                            "application/pdf"
                        )
                    }

                    with st.spinner(
                        "Uploading and extracting resume..."
                    ):

                        response = requests.post(
                            f"{API_URL}/resume/upload",
                            files=files,
                            timeout=60
                        )

                    if response.status_code == 200:

                        result = response.json()

                        st.session_state.resume_uploaded = True

                        st.session_state.uploaded_resume_name = (
                            uploaded_file.name
                        )

                        st.session_state.resume_text = (
                            result["resume_text"]
                        )

                        st.session_state.analysis_result = None

                        st.session_state.chat_history = []

                        st.session_state.upload_success = True

                        st.rerun()

                    else:

                        st.error(response.text)

                except requests.exceptions.RequestException as error:

                    st.error(
                        f"Backend connection failed: {error}"
                    )


        # CURRENT RESUME STATUS

        if st.session_state.resume_uploaded:

            st.success(
                f"Active Resume: "
                f"{st.session_state.uploaded_resume_name}"
            )

            st.metric(
                "Characters Extracted",
                len(st.session_state.resume_text)
            )

            with st.expander("View Extracted Resume Text"):

                st.text(st.session_state.resume_text)


    # ======================================
    # JOB DESCRIPTION
    # ======================================

    with col2:

        st.markdown("### 💼 Job Description")

        st.markdown(
            "Paste the job description you want to analyze."
        )

        job_description = st.text_area(
            "Job Description",
            height=220,
            placeholder=(
                "Paste the complete job description here...\n\n"
                "Example:\n"
                "Python Developer\n"
                "Required Skills:\n"
                "- Python\n"
                "- FastAPI\n"
                "- SQL\n"
                "- REST APIs"
            ),
            key="jd_input",
            label_visibility="collapsed"
        )

        st.caption(
            "Tip: Include responsibilities, required skills "
            "and qualifications for better analysis."
        )


    # ======================================
    # ANALYZE RESUME
    # ======================================

    st.markdown("---")

    if st.button(
        "🚀 Analyze My Career Match",
        use_container_width=True
    ):

        if not st.session_state.resume_uploaded:

            st.warning("Please upload your resume first.")

        elif not job_description.strip():

            st.warning("Please enter a job description.")

        else:

            try:

                with st.spinner(
                    "Analyzing resume and generating recommendations..."
                ):

                    response = requests.post(
                        f"{API_URL}/agent/recommendations",
                        json={
                            "job_description": job_description
                        },
                        timeout=180
                    )

                if response.status_code == 200:

                    st.session_state.analysis_result = (
                        response.json()
                    )

                    st.session_state.job_description = (
                        job_description
                    )

                    st.success(
                        "Career matching analysis completed!"
                    )

                else:

                    st.error(response.text)

            except requests.exceptions.RequestException as error:

                st.error(
                    f"Backend connection failed: {error}"
                )


    # ======================================
    # ANALYSIS RESULTS
    # ======================================

    if st.session_state.analysis_result:

        result = st.session_state.analysis_result

        match_result = result["match_result"]

        score = match_result["compatibility_score"]

        st.markdown("---")

        st.markdown("## Your Career Match Results")

        score_col, info_col = st.columns([1, 2])


        # COMPATIBILITY SCORE

        with score_col:

            render_score_gauge(score)

            st.caption(
                "This score is not a probability of getting hired."
            )


        # AI CAREER INSIGHTS

        with info_col:

            st.markdown("### AI Career Insights")

            st.write(
                "Review the matched skills, missing skills "
                "and recommendations below."
            )


        st.markdown("---")


        # ==================================
        # MATCHED AND MISSING SKILLS
        # ==================================

        matched_col, missing_col = st.columns(2, gap="large")


        # MATCHED SKILLS

        with matched_col:

            st.markdown("### ✅ Matched Skills")

            matched_skills = match_result["matched_skills"]

            if matched_skills:

                render_skill_badges(
                    matched_skills,
                    "matched"
                )

            else:

                st.info("No matching skills identified.")


        # MISSING SKILLS

        with missing_col:

            st.markdown("### ⚠️ Missing Skills")

            missing_skills = match_result["missing_skills"]

            if missing_skills:

                render_skill_badges(
                    missing_skills,
                    "missing"
                )

            else:

                st.success("No missing skills identified.")


        st.markdown("---")


        # ==================================
        # AI RECOMMENDATIONS
        # ==================================

        st.markdown("## ✨ AI Career Recommendations")

        with st.container(border=True):

            st.markdown(
                result["ai_recommendations"]
            )

# ==========================================
# PAGE 2: AI CAREER ASSISTANT
# ==========================================

elif page == "AI Career Assistant":

    st.markdown("## AI Career Assistant")

    st.markdown(
        "Your personal AI career copilot. Ask questions about "
        "your resume, skills, projects and career opportunities."
    )

    st.markdown("---")

    if not st.session_state.resume_uploaded:

        st.warning(
            "Please upload your resume from the Career Dashboard "
            "before starting a conversation."
        )

    else:

        st.success(
            f"Chatting with: "
            f"{st.session_state.uploaded_resume_name}"
        )


        # ==================================
        # DISPLAY CHAT HISTORY
        # ==================================

        for message in st.session_state.chat_history:

            with st.chat_message(message["role"]):

                st.markdown(message["content"])

                if message["role"] == "assistant":

                    retrieved_chunks = message.get(
                        "retrieved_chunks", []
                    )

                    if retrieved_chunks:

                        with st.expander(
                            "View Retrieved Resume Information"
                        ):

                            for chunk in retrieved_chunks:

                                st.write(chunk)
        # ==================================
        # CHAT INPUT
        # ==================================

        question = st.chat_input(
            "Ask your AI career assistant anything..."
        )

        if question:

            previous_history = (
                st.session_state.chat_history.copy()
            )

            with st.chat_message("user"):

                st.markdown(question)

            with st.chat_message("assistant"):

                with st.spinner("Wait... thinking!! 🤔"):

                    try:

                        response = requests.post(
                            f"{API_URL}/agent/chat",
                            json={
                                "question": question,
                                "chat_history": previous_history
                            },
                            timeout=180
                        )

                        if response.status_code == 200:

                            result = response.json()

                            answer = result["answer"]

                            st.markdown(answer)

                            with st.expander(
                                "View Retrieved Resume Information"
                            ):

                                for chunk in result["retrieved_chunks"]:

                                    st.write(chunk)


                            st.session_state.chat_history.append(
                                {
                                    "role": "user",
                                    "content": question
                                }
                            )

                            st.session_state.chat_history.append(
                                {
                                    "role": "assistant",
                                    "content": answer,
                                    "retrieved_chunks": result.get("retrieved_chunks", [])
                                }
                            )

                        else:

                            st.error(response.text)

                    except requests.exceptions.RequestException as error:

                        st.error(
                            f"Backend connection failed: {error}"
                        )


        # ==================================
        # CLEAR CHAT
        # ==================================

        if st.button("🗑️ Clear Conversation"):

            st.session_state.chat_history = []

            st.rerun()

import streamlit as st
from pathlib import Path

from chatbot import get_answer


# =====================================================
# PROJECT PATH
# =====================================================

BASE_DIR = Path(__file__).resolve().parent


# =====================================================
# PAGE SETTINGS
# =====================================================

st.set_page_config(
    page_title="SRMU AI Assistant",
    page_icon="🎓",
    layout="wide"
)


# =====================================================
# CUSTOM CSS
# =====================================================

st.markdown(
    """
<style>

.block-container {
    max-width: 1500px;
    padding-top: 1.5rem;
    padding-bottom: 3rem;
}


/* Campus Image */

.stImage img {
    border-radius: 22px;
    height: 360px;
    object-fit: cover;
}


/* Main Title */

.big-title {
    font-size: 48px;
    font-weight: 800;
    margin-top: 25px;
    margin-bottom: 5px;
}


/* Subtitle */

.sub-title {
    font-size: 18px;
    color: #aeb4c0;
}


/* Online Badge */

.online {
    display: inline-block;
    margin-top: 15px;
    padding: 7px 16px;
    border-radius: 20px;
    background-color: #123d29;
    color: #4ade80;
    font-size: 14px;
    font-weight: 600;
}


/* Buttons */

.stButton > button {
    min-height: 52px;
    border-radius: 12px;
    font-weight: 600;
}


/* Chat */

.stChatMessage {
    border-radius: 15px;
}


/* Footer */

.footer {
    text-align: center;
    color: #888888;
    padding: 25px;
    margin-top: 35px;
}

</style>
""",
    unsafe_allow_html=True
)


# =====================================================
# SIDEBAR
# =====================================================

with st.sidebar:

    st.title("🎓 SRMU")

    st.caption(
        "AI College Assistant"
    )

    st.divider()

    st.subheader(
        "🧭 Navigation"
    )

    st.info(
        "🤖 AI Assistant"
    )

    st.write("📚 Courses")
    st.write("💰 Fees")
    st.write("📝 Admission")
    st.write("🏠 Hostel")
    st.write("🎓 Scholarships")
    st.write("📞 Contact")

    st.divider()

    st.subheader(
        "⚡ Quick Help"
    )

    st.caption(
        "Ask me about BCA, B.Tech, fees, "
        "admission, hostel and scholarships."
    )

    if st.button(
        "🗑️ Clear Chat",
        use_container_width=True
    ):

        st.session_state.messages = []

        st.rerun()


# =====================================================
# CAMPUS IMAGE
# =====================================================

image_path = BASE_DIR / "srmu_campus.jpg"

if image_path.exists():

    st.image(
        str(image_path),
        use_container_width=True
    )


# =====================================================
# HEADER
# =====================================================

st.markdown(
    '<div class="big-title">'
    '🎓 SRMU AI Assistant'
    '</div>',
    unsafe_allow_html=True
)


st.markdown(
    '<div class="sub-title">'
    'Your smart assistant for '
    'Shri Ramswaroop Memorial University'
    '</div>',
    unsafe_allow_html=True
)


st.markdown(
    '<div class="online">'
    '🟢 AI Assistant Online'
    '</div>',
    unsafe_allow_html=True
)


# =====================================================
# EXPLORE SRMU
# =====================================================

st.subheader(
    "🌟 Explore SRMU"
)


col1, col2, col3 = st.columns(3)


# =====================================================
# COURSES CARD
# =====================================================

with col1:

    with st.container(
        border=True
    ):

        st.markdown(
            "### 📚 Courses"
        )

        st.write(
            "Explore BCA and B.Tech programs "
            "offered by SRMU."
        )

        st.caption(
            "BCA • B.Tech"
        )


# =====================================================
# ADMISSION CARD
# =====================================================

with col2:

    with st.container(
        border=True
    ):

        st.markdown(
            "### 📝 Admission"
        )

        st.write(
            "Get information about eligibility, "
            "application and admission."
        )

        st.caption(
            "Eligibility • Application • Process"
        )


# =====================================================
# SCHOLARSHIP CARD
# =====================================================

with col3:

    with st.container(
        border=True
    ):

        st.markdown(
            "### 🎓 Scholarships"
        )

        st.write(
            "Learn about SRMU scholarships "
            "and scholarship opportunities."
        )

        st.caption(
            "Merit • SRMUSET • Scholarships"
        )


# =====================================================
# QUICK QUESTIONS
# =====================================================

st.subheader(
    "💡 Quick Questions"
)


q1, q2, q3, q4, q5 = st.columns(5)


quick_question = None


# BCA FEES

with q1:

    if st.button(
        "💰 BCA Fees",
        use_container_width=True
    ):

        quick_question = (
            "What is the BCA fee?"
        )


# BCA ELIGIBILITY

with q2:

    if st.button(
        "📚 BCA Eligibility",
        use_container_width=True
    ):

        quick_question = (
            "What is the BCA eligibility?"
        )


# BTECH

with q3:

    if st.button(
        "⚙️ B.Tech",
        use_container_width=True
    ):

        quick_question = (
            "Does SRMU offer B.Tech?"
        )


# BTECH BRANCHES

with q4:

    if st.button(
        "🏫 B.Tech Branches",
        use_container_width=True
    ):

        quick_question = (
            "What B.Tech branches are available?"
        )


# ADMISSION

with q5:

    if st.button(
        "📝 Admission",
        use_container_width=True
    ):

        quick_question = (
            "How can I apply for admission?"
        )


# =====================================================
# CHAT SECTION
# =====================================================

st.subheader(
    "💬 Chat with SRMU AI"
)


st.caption(
    "Ask anything about SRMU, BCA, B.Tech, "
    "fees, admission, hostel and scholarships."
)


# =====================================================
# CHAT HISTORY
# =====================================================

if "messages" not in st.session_state:

    st.session_state.messages = []


for message in st.session_state.messages:

    with st.chat_message(
        message["role"]
    ):

        st.write(
            message["content"]
        )


# =====================================================
# CHAT INPUT
# =====================================================

question = st.chat_input(
    "Ask anything about SRMU..."
)


# =====================================================
# QUICK QUESTION
# =====================================================

if quick_question:

    question = quick_question


# =====================================================
# PROCESS QUESTION
# =====================================================

if question:

    # USER MESSAGE

    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )


    with st.chat_message(
        "user"
    ):

        st.write(
            question
        )


    # AI RESPONSE

    with st.chat_message(
        "assistant"
    ):

        with st.spinner(
            "Thinking..."
        ):

            answer = get_answer(
                question
            )

        st.write(
            answer
        )


    # SAVE AI RESPONSE

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )


# =====================================================
# FOOTER
# =====================================================

st.divider()


st.markdown(
    """
<div class="footer">

🎓 <b>SRMU AI College Assistant</b>

<br>

Powered by Python • NLP • Machine Learning • Gemini AI

<br>

Shri Ramswaroop Memorial University

</div>
""",
    unsafe_allow_html=True
)
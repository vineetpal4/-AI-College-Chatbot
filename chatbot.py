import os
import re
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv
from google import genai

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# ============================================================
# PATH SETUP
# ============================================================

BASE_DIR = Path(__file__).resolve().parent


# ============================================================
# LOAD ENVIRONMENT
# ============================================================

load_dotenv(BASE_DIR / ".env")

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")


# ============================================================
# GEMINI CLIENT
# ============================================================

client = None

if GEMINI_API_KEY:
    try:
        client = genai.Client(api_key=GEMINI_API_KEY)
    except Exception:
        client = None


# ============================================================
# LOAD COLLEGE DATA
# ============================================================

CSV_PATH = BASE_DIR / "college_data.csv"

data = pd.read_csv(CSV_PATH)

data["question"] = data["question"].astype(str)
data["answer"] = data["answer"].astype(str)

questions = data["question"].tolist()
answers = data["answer"].tolist()



# TF-IDF MODEL


vectorizer = TfidfVectorizer(
    lowercase=True,
    ngram_range=(1, 2),
    stop_words="english"
)

question_vectors = vectorizer.fit_transform(questions)


# ============================================================
# TEXT NORMALIZATION
# ============================================================

def normalize_text(text):
    """
    User question ko clean format me convert karta hai.
    """

    text = str(text).lower().strip()

    text = text.replace("b.tech", "btech")
    text = text.replace("b tech", "btech")

    text = re.sub(r"[^\w\s]", " ", text)

    text = re.sub(r"\s+", " ", text).strip()

    return text


# ============================================================
# GEMINI FUNCTION
# ============================================================

def ask_gemini(user_question):
    """
    General questions ke liye Gemini use hota hai.
    """

    if client is None:
        return (
            "⚠️ Gemini AI is not connected right now.\n\n"
            "Please check your GEMINI_API_KEY in the .env file."
        )

    try:

        response = client.models.generate_content(
            model="gemini-3.6-flash",

            contents=f"""
You are a helpful AI assistant.

User question:
{user_question}

Give a clear, accurate and beginner-friendly answer.

Important rules:
- Answer the exact question asked.
- Do not give an SRMU answer unless the user asks about SRMU.
- Do not assume the question is about BCA or B.Tech.
- Use simple English.
- Use headings and bullet points when useful.
- Keep the answer concise but useful.
"""
        )

        if response and response.text:
            return response.text.strip()

        return "Sorry, I could not generate an answer."

    except Exception as e:

        print("Gemini Error:", e)

        return (
            "⚠️ Sorry, I could not connect to Gemini right now.\n\n"
            "Please check your API key or internet connection."
        )


# ============================================================
# BCA HANDLER
# ============================================================

def handle_bca(question):

    # --------------------------------------------------------
    # BCA FEE
    # --------------------------------------------------------

    if "fee" in question or "fees" in question or "cost" in question:

        return (
            "### 💰 BCA Fee\n\n"
            "The BCA fee at SRMU is **₹85,000 per year** "
            "according to the listed 2026–27 admission information."
        )

    # --------------------------------------------------------
    # BCA DURATION
    # --------------------------------------------------------

    if (
        "duration" in question
        or "how long" in question
        or "years" in question
    ):

        return (
            "### ⏳ BCA Duration\n\n"
            "The BCA program has a duration of **3 years**."
        )

    # --------------------------------------------------------
    # BCA ELIGIBILITY
    # --------------------------------------------------------

    if (
        "eligibility" in question
        or "eligible" in question
        or "qualification" in question
        or "marks" in question
    ):

        return (
            "### 📚 BCA Eligibility\n\n"
            "Candidates applying for BCA need **10+2 or equivalent** "
            "from a recognized board with the required marks "
            "specified by SRMU."
        )

    # --------------------------------------------------------
    # BCA SUBJECTS
    # --------------------------------------------------------

    if (
        "subject" in question
        or "subjects" in question
        or "syllabus" in question
        or "study" in question
    ):

        return (
            "### 📖 BCA Subjects\n\n"
            "BCA generally includes subjects related to:\n\n"
            "- Programming\n"
            "- Database Management\n"
            "- Computer Networks\n"
            "- Web Development\n"
            "- Software Development\n"
            "- Computer Applications"
        )

    # --------------------------------------------------------
    # BCA CAREER
    # --------------------------------------------------------

    if (
        "job" in question
        or "career" in question
        or "scope" in question
        or "software" in question
    ):

        return (
            "### 💼 BCA Career\n\n"
            "After BCA, students can explore entry-level roles such as:\n\n"
            "- Software Developer\n"
            "- Web Developer\n"
            "- Software Tester\n"
            "- Technical Support\n"
            "- Junior Programmer\n\n"
            "Students can also pursue **MCA** or other higher studies."
        )

    # --------------------------------------------------------
    # BCA DEFAULT
    # --------------------------------------------------------

    return (
        "### 🎓 BCA\n\n"
        "**BCA (Bachelor of Computer Applications)** is a "
        "3-year undergraduate program focused on computer "
        "applications, programming and software-related subjects."
    )


# ============================================================
# BTECH HANDLER
# ============================================================

def handle_btech(question):

    # --------------------------------------------------------
    # BTECH CSE FEE
    # --------------------------------------------------------

    if (
        "fee" in question
        or "fees" in question
        or "cost" in question
    ):

        if "cse" in question:

            return (
                "### 💰 B.Tech CSE Fee\n\n"
                "The B.Tech Computer Science and Engineering "
                "(CSE) course fee at SRMU is **₹1,52,000 per year**."
            )

        if (
            "artificial intelligence" in question
            or "machine learning" in question
            or "ai ml" in question
        ):

            return (
                "### 💰 B.Tech AI & ML Fee\n\n"
                "The B.Tech CSE with Artificial Intelligence "
                "and Machine Learning course fee is "
                "**₹1,70,000 per year**."
            )

        if "data science" in question:

            return (
                "### 💰 B.Tech Data Science & AI Fee\n\n"
                "The B.Tech CSE with Data Science and Artificial "
                "Intelligence course fee is **₹1,70,000 per year**."
            )

        return (
            "### 💰 B.Tech Fee\n\n"
            "B.Tech fees vary depending on the branch or program.\n\n"
            "For example:\n\n"
            "- **B.Tech CSE:** ₹1,52,000/year\n"
            "- **B.Tech AI & ML:** ₹1,70,000/year\n"
            "- **B.Tech Data Science & AI:** ₹1,70,000/year"
        )

    # --------------------------------------------------------
    # BTECH DURATION
    # --------------------------------------------------------

    if (
        "duration" in question
        or "how long" in question
    ):

        return (
            "### ⏳ B.Tech Duration\n\n"
            "B.Tech is generally a **4-year undergraduate "
            "engineering program**."
        )

    # --------------------------------------------------------
    # BTECH ELIGIBILITY
    # --------------------------------------------------------

    if (
        "eligibility" in question
        or "eligible" in question
        or "qualification" in question
    ):

        return (
            "### 📚 B.Tech Eligibility\n\n"
            "B.Tech admission requires **10+2 or equivalent** "
            "with the required subjects and marks specified by SRMU."
        )

    # --------------------------------------------------------
    # BTECH CSE
    # --------------------------------------------------------

    if "cse" in question:

        return (
            "### 💻 B.Tech CSE\n\n"
            "Yes, SRMU offers **B.Tech in Computer Science "
            "and Engineering (CSE)**.\n\n"
            "**Duration:** 4 years\n\n"
            "**Fee:** ₹1,52,000 per year"
        )

    # --------------------------------------------------------
    # BTECH AI & ML
    # --------------------------------------------------------

    if (
        "artificial intelligence" in question
        or "machine learning" in question
        or "ai ml" in question
    ):

        return (
            "### 🤖 B.Tech AI & ML\n\n"
            "Yes, SRMU offers B.Tech programs with "
            "**Artificial Intelligence and Machine Learning**."
        )

    # --------------------------------------------------------
    # BTECH DATA SCIENCE
    # --------------------------------------------------------

    if "data science" in question:

        return (
            "### 📊 B.Tech Data Science & AI\n\n"
            "Yes, SRMU offers a B.Tech program in "
            "**Data Science and AI**."
        )

    # --------------------------------------------------------
    # BTECH CYBER SECURITY
    # --------------------------------------------------------

    if "cyber" in question:

        return (
            "### 🔐 B.Tech Cyber Security\n\n"
            "Yes, SRMU offers a B.Tech program in "
            "**Cyber Security**."
        )

    # --------------------------------------------------------
    # BTECH MECHANICAL
    # --------------------------------------------------------

    if "mechanical" in question:

        return (
            "### ⚙️ B.Tech Mechanical Engineering\n\n"
            "Yes, SRMU offers B.Tech in "
            "**Mechanical Engineering**."
        )

    # --------------------------------------------------------
    # BTECH CIVIL
    # --------------------------------------------------------

    if "civil" in question:

        return (
            "### 🏗️ B.Tech Civil Engineering\n\n"
            "Yes, SRMU offers B.Tech in "
            "**Civil Engineering**."
        )

    # --------------------------------------------------------
    # BTECH ELECTRICAL
    # --------------------------------------------------------

    if "electrical" in question:

        return (
            "### ⚡ B.Tech Electrical Engineering\n\n"
            "Yes, SRMU offers B.Tech in "
            "**Electrical Engineering**."
        )

    # --------------------------------------------------------
    # BTECH ECE
    # --------------------------------------------------------

    if "ece" in question or "electronics" in question:

        return (
            "### 📡 B.Tech ECE\n\n"
            "Yes, SRMU offers B.Tech in "
            "**Electronics and Communication Engineering**."
        )

    # --------------------------------------------------------
    # BTECH BIOTECHNOLOGY
    # --------------------------------------------------------

    if (
        "biotechnology" in question
        or "biotech" in question
    ):

        return (
            "### 🧬 B.Tech Biotechnology\n\n"
            "Yes, SRMU offers B.Tech in "
            "**Biotechnology**."
        )

    # --------------------------------------------------------
    # BTECH DEFAULT
    # --------------------------------------------------------

    return (
        "### 🎓 B.Tech\n\n"
        "Yes, SRMU offers B.Tech programs in engineering "
        "and related fields."
    )


# ============================================================
# GENERAL TOPICS
# ============================================================

GENERAL_TOPICS = [

    # AI
    "artificial intelligence",
    "ai",

    # Machine Learning
    "machine learning",
    "ml",
    "deep learning",

    # Programming
    "java",
    "python",
    "programming",
    "coding",
    "c++",
    "javascript",

    # Computer Science
    "computer science",
    "algorithm",
    "algorithms",
    "data structure",
    "data structures",
    "database",
    "sql",
    "software",

    # AI fields
    "nlp",
    "natural language processing",
    "computer vision",
    "neural network",
    "neural networks",
    "robotics",

    # Security
    "cyber security",
    "cybersecurity"
]


# ============================================================
# CHECK GENERAL QUESTION
# ============================================================

def is_general_question(question):

    for topic in GENERAL_TOPICS:

        if topic in question:
            return True

    return False


# ============================================================
# CHECK SRMU / COLLEGE QUESTION
# ============================================================

def is_college_question(question):

    college_keywords = [

        "srmu",
        "university",
        "college",
        "admission",
        "scholarship",
        "srmu set",
        "hostel",
        "campus",
        "library",
        "application",
        "apply",
        "helpline",
        "contact",
        "location",
        "fee",
        "fees",
        "course",
        "courses",
        "bca",
        "btech",
        "b tech",
        "b.tech"
    ]

    for keyword in college_keywords:

        if keyword in question:
            return True

    return False


# ============================================================
# COLLEGE TF-IDF SEARCH
# ============================================================

def search_college_data(user_question):

    user_vector = vectorizer.transform([user_question])

    similarity = cosine_similarity(
        user_vector,
        question_vectors
    )

    best_match_index = similarity.argmax()

    best_score = float(
        similarity[0][best_match_index]
    )

    # Stronger threshold to prevent wrong answers
    if best_score >= 0.55:

        return answers[best_match_index]

    return None


# ============================================================
# MAIN CHATBOT FUNCTION
# ============================================================

def get_answer(user_question):

    if not user_question:
        return "Please enter a question."

    question = normalize_text(user_question)

    # ========================================================
    # 1. BCA QUESTIONS
    # ========================================================

    if "bca" in question:

        return handle_bca(question)


    # ========================================================
    # 2. BTECH QUESTIONS
    # ========================================================

    if "btech" in question:

        return handle_btech(question)


    # ========================================================
    # 3. GENERAL AI / PROGRAMMING QUESTIONS
    # ========================================================

    if is_general_question(question):

        return ask_gemini(user_question)


    # ========================================================
    # 4. SRMU / COLLEGE QUESTIONS
    # ========================================================

    if is_college_question(question):

        college_answer = search_college_data(question)

        if college_answer:

            return college_answer

        # If CSV does not have a strong match
        return ask_gemini(user_question)


    # ========================================================
    # 5. UNKNOWN / GENERAL QUESTIONS
    # ========================================================

    return ask_gemini(user_question)
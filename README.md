SRMU AI College Chatbot
AI-Powered College Information Assistant

Overview
The SRMU AI College Chatbot is an intelligent web application built to help students and prospective applicants quickly find accurate information about Shri Ramswaroop Memorial University (SRMU). Instead of searching manually through long web pages or brochures, users can simply ask questions in plain English and get instant, relevant answers powered by Natural Language Processing (NLP).

Key Features
Smart Question Answering: Understands user questions and responds with accurate college information.
NLP-Based Search: Uses TF-IDF and Cosine Similarity to match user queries with the closest answer in the dataset.
Fast & Reliable: Delivers instant responses from a structured CSV knowledge base.
Clean Web Interface: Built with Streamlit for simple, interactive, and hassle-free use.
Campus Preview: Displays SRMU campus imagery directly within the application.

Technologies Used
Python: Core backend programming and application logic.
Streamlit: Frontend web interface for smooth user interaction.
Scikit-learn: Machine learning tools for text processing and similarity calculation.
TF-IDF: Converts text questions into numerical vectors for accurate comparison.
Cosine Similarity: Measures how closely a user's question matches stored queries.
Pandas: Reads, cleans, and manages the college dataset.
CSV: Lightweight, structured storage for college questions and answers.

How It Works
1. A user types a college-related question into the chatbot interface.
2. The text is processed and converted into numerical vectors using TF-IDF.
3. Cosine Similarity compares the user's question against the stored questions in the dataset.
4. The system identifies the best-matching answer.
5. The relevant response is immediately displayed on the screen.

Project Structure
AI-College-Chatbot/
app.py (Main Streamlit web application)
chatbot.py (NLP processing and answer-matching logic)
college_data.csv (Dataset containing college FAQs and answers)
srmu_campus.jpg (SRMU campus image)
requirements.txt (List of required Python libraries)
.gitignore (Files ignored by Git)
README.md (Project documentation)

How to Run Locally
1. Clone the repository:
   git clone https://github.com/vineetpal4/-AI-College-Chatbot.git

2. Open the project folder:
   cd -AI-College-Chatbot

3. Install required packages:
   pip install -r requirements.txt

4. Start the application:
   streamlit run app.py

Project Goal
The goal of this project is to make university information easier to access through a simple, automated, and interactive chatbot—saving time for both students and admission seekers.

Future Scope
Integrating Large Language Models (LLMs) for more natural, conversational replies.
Adding voice input and audio response support.
Improving query understanding for complex or multi-part questions.
Connecting to live university updates and announcements.
Optimizing the layout for seamless mobile usage.

Developer
Vineet Pal
B.Tech – Computer Science Engineering (Data Science & AI)
GitHub: vineetpal4

If you find this project helpful, feel free to star the repository.
Screenshots
Homepage Interface
![SRMU AI Assistant Homepage](screenshots/homepage.png)

Question-Answer Response
![SRMU AI Assistant Chat Response](screenshots/chat_response.png)
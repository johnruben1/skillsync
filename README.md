# SkillSync AI: Precision Onboarding Engine

SkillSync AI is a data-driven solution designed to eliminate redundant corporate training. By performing a delta-analysis between a candidate's resume and specific job requirements, the engine identifies competency gaps, allowing hires to focus on high-priority learning.

## 🚀 Overview
Standard onboarding often forces lateral hires to sit through training for tools they have already mastered. SkillSync AI uses a keyword-matching engine to identify what a user already knows, generating a personalized "Learning Pathway" that skips proficient modules.

## 🛠️ Technical Logic
The platform cross-references two primary data sources:
1. **Requirement Database:** Built from `job_title_des.csv`.
2. **User Input:** Extracted text from uploaded Resumes (PDF, CSV, or TXT).

The engine tokenizes job descriptions, filters for core technical keywords, and performs a case-insensitive pattern match against resume content to determine "Verified" vs. "Gap" status.

## 📦 Tech Stack
* **Framework:** Streamlit (Python)
* **Data Processing:** Pandas
* **File Parsing:** pypdf
* **Logic:** Regular Expressions (Regex)

## ⚙️ Setup & Installation

To run SkillSync AI locally, follow these steps:

1. **Clone the repository:**
~~~bash
git clone https://github.com/johnruben1/skillsync.git
~~~

2. **Install dependencies:**
~~~bash
pip install -r requirements.txt
~~~

3. **Launch the application:**
~~~bash
python -m streamlit run app.py
~~~

## 🧠 Reasoning Trace
In compliance with explainability standards, every analysis includes a **Reasoning Trace**. This section provides a transparent view of the logic used to generate the roadmap, ensuring the user understands the data grounding behind each recommendation.

---
*Developed for the 2026 CodeForge Hackathon.*
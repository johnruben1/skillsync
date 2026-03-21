# SkillSync AI: Precision Onboarding Engine

SkillSync AI is a data-driven solution designed to eliminate redundant corporate training. By performing a delta-analysis between a candidate's resume and specific job requirements, the engine identifies competency gaps, allowing hires to focus on high-priority learning.

## 🚀 Overview
Standard onboarding often forces lateral hires to sit through training for tools they have already mastered. SkillSync AI uses a keyword-matching engine to identify what a user already knows, generating a personalized "Learning Pathway" that skips proficient modules.

## 📊 Data Sources
The engine is grounded in industry-standard datasets to ensure accurate skill mapping:
* **Job Descriptions:** Sourced from the [Jobs and Job Description Dataset](https://www.kaggle.com/datasets/kshitizregmi/jobs-and-job-description) (Kshitiz Regmi, Kaggle).
* **Resume Samples:** Patterns modeled after the [Resume Dataset](https://www.kaggle.com/datasets/snehaanbhawal/resume-dataset) (Snehan Bhawal, Kaggle).

## 🛠️ Technical Logic
The platform cross-references the requirement database (`job_title_des.csv`) against user-provided resumes. The engine tokenizes job descriptions, filters for core technical keywords, and performs a case-insensitive pattern match to determine "Verified" vs. "Gap" status.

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
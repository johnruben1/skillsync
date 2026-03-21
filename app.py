import streamlit as st
import pandas as pd
from pypdf import PdfReader
import re

# --- 1. PROFESSIONAL UI STYLING ---
st.set_page_config(page_title="SkillSync AI", layout="centered")

st.markdown(f"""
    <style>
    /* Main Action Buttons: Blue with White Text */
    div.stButton > button {{
        background-color: #007bff !important;
        color: white !important;
        border-radius: 5px !important;
        font-weight: bold !important;
        border: none !important;
    }}
    /* Tabs: Standard vs Custom (Light Grey Text) */
    button[data-baseweb="tab"] {{
        color: #D3D3D3 !important; 
        background-color: transparent !important;
    }}
    /* Selected Tab: Highlighted Blue */
    button[data-baseweb="tab"][aria-selected="true"] {{
        color: #007bff !important;
        border-bottom: 2px solid #007bff !important;
    }}
    </style>
    """, unsafe_allow_html=True)

st.title("SkillSync AI")
st.subheader("Precision Onboarding Engine")
st.markdown("---")

# --- 2. DATA LOADING ---
@st.cache_data
def load_job_data():
    try:
        df = pd.read_csv('job_title_des.csv')
        df.columns = df.columns.str.strip() # Clean invisible spaces
        return df
    except Exception as e:
        st.error(f"Error loading CSV: {e}")
        # Fallback if the file is missing
        return pd.DataFrame({'Job Title': ['Software Engineer'], 'Description': ['Python, SQL']})

jobs_db = load_job_data()

# --- 3. TARGET ROLE SELECTION ---
st.write("### 1. Define Target Role")
tab1, tab2 = st.tabs(["⚙️ Standard Roles", "⚙️ Custom"])

with tab1:
    # Uses the exact name you confirmed: "Job Title"
    selected_role = st.selectbox("Select Role:", jobs_db['Job Title'].tolist(), label_visibility="collapsed")

with tab2:
    custom_job = st.text_input("Define specific role:", placeholder="e.g. Senior DevOps")

target_job = custom_job if custom_job else selected_role

# --- 4. INPUTS ---
st.write("### 2. Analysis Input")
col1, col2 = st.columns(2)
with col1:
    resume_file = st.file_uploader("Upload Resume (PDF/CSV/TXT)", type=["pdf", "csv", "txt"])
with col2:
    with st.expander("Optional: Job Description"):
        jd_file = st.file_uploader("Upload specific JD", type=["pdf", "csv", "txt"], label_visibility="collapsed")

# --- 5. THE DYNAMIC ANALYSIS ENGINE ---
if resume_file:
    with st.status("Performing Gap Analysis...", expanded=False) as status:
        
        # A. PARSING RESUME
        resume_text = ""
        if resume_file.name.endswith('.pdf'):
            resume_text = " ".join([page.extract_text() for page in PdfReader(resume_file).pages])
        elif resume_file.name.endswith('.csv'):
            resume_text = pd.read_csv(resume_file).to_string()
        else:
            resume_text = resume_file.read().decode("utf-8")
        
        # B. DYNAMIC SKILL EXTRACTION (The "Skill-Hunter")
        job_info = jobs_db[jobs_db['Job Title'] == target_job]
        description = job_info.iloc[0, 2] if not job_info.empty else "" # Grabbing 3rd column (Index 2)
        
        # A list of common skills to look for in the text
        skill_dictionary = [
            "Python", "Java", "JavaScript", "React", "Node.js", "SQL", "Docker", "AWS", 
            "Flutter", "Django", "Machine Learning", "Swift", "C++", "HTML", "CSS", "Git",
            "Statistics", "Deep Learning", "Rest API", "Objective-C", "Redux", "Angular"
        ]
        
        # Scan the description for these skills
        required_skills = []
        for s in skill_dictionary:
            if s.lower() in str(description).lower():
                required_skills.append(s)
        
        # Safety: If the description is empty or no skills found, use these defaults
        if len(required_skills) < 2:
            required_skills = ["Technical Communication", "Project Management", "Problem Solving"]
        
        required_skills = required_skills[:6] # Limit to top 6

        # C. KEYWORD MATCHING
        results = []
        for skill in required_skills:
            if skill.lower() in resume_text.lower():
                results.append({"Competency": skill, "Status": "✅ Verified", "Action": "Skip (Proficient)"})
            else:
                results.append({"Competency": skill, "Status": "❌ Gap Detected", "Action": f"Enroll: {skill} 101"})
        
        status.update(label="Analysis Complete!", state="complete")

    # --- 6. DISPLAY RESULTS ---
    st.header(f"Learning Pathway: {target_job}")
    st.table(pd.DataFrame(results))

    # REASONING TRACE (Requirement 42)
    with st.chat_message("assistant"):
        st.write(f"**Reasoning Trace:** The engine extracted core competencies from the '{target_job}' profile in your database. By cross-referencing these against your document, we identified {len(results)} priority areas for your onboarding.")

st.markdown("---")
st.caption("© 2026 SkillSync AI | Submission for CodeForge Hackathon")
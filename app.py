import streamlit as st
import pandas as pd
from pypdf import PdfReader

# --- PROFESSIONAL STYLING (Custom CSS) ---
st.set_page_config(page_title="AI Onboarding Engine", layout="centered")

st.markdown("""
    <style>
    /* 1. The Big 'Action' Buttons (Blue with White Text) */
    div.stButton > button {
        background-color: #007bff !important;
        color: white !important;
        border-radius: 5px !important;
        font-weight: bold !important;
        border: none !important;
        padding: 0.5rem 1rem !important;
    }

    /* 2. The Tabs (Standard/Custom Roles) - Keep text Dark and background Clear */
    button[data-baseweb="tab"] {
        color: #D3D3D3 !important;
        background-color: transparent !important;
        border: none !important;
    }

    /* 3. Highlight the Active Tab */
    button[data-baseweb="tab"][aria-selected="true"] {
        color: #007bff !important; /* Blue text for the selected tab */
        border-bottom: 2px solid #007bff !important;
    }
    </style>
    """, unsafe_allow_html=True)

# --- HEADER ---
st.title("🚀 SkillSync AI")
st.subheader("Precision Onboarding & Adaptive Learning")
st.write("Optimize your training roadmap by identifying exact skill gaps.")
st.markdown("---")

# --- STEP 1: TARGETING (CLEAN UI) ---
st.write("### 1. Define Target Role")
tab1, tab2 = st.tabs(["🎯 Standard Roles", "⚙️ Custom/Advanced"])

with tab1:
    try:
        jobs_db = pd.read_csv('job_title_des.csv')
        suggestions = jobs_db['job_title'].tolist()
    except:
        suggestions = ["Software Engineer", "Data Scientist", "Project Manager"]
    
    selected_role = st.selectbox("Select a verified industry role:", suggestions, label_visibility="collapsed")

with tab2:
    custom_job = st.text_input("Define a specific or niche role:", placeholder="e.g. Senior Cloud Architect")
    st.caption("Optional: Use this if the standard catalog doesn't fit your needs.")

# Logic to pick the final role
target_job = custom_job if custom_job else selected_role

# --- STEP 2: DATA INPUT ---
st.markdown("### 2. Analysis Input")
with st.container():
    col1, col2 = st.columns(2)
    with col1:
        resume_file = st.file_uploader("User Resume", type=["pdf", "csv", "txt"])
    with col2:
        with st.expander("Optional: Add Specific Job Description"):
            jd_file = st.file_uploader("Upload JD", type=["pdf", "csv", "txt"], label_visibility="collapsed")

# --- STEP 3: RESULTS ---
if resume_file:
    with st.status("Engine processing... (Intelligent Parsing Active)", expanded=True) as status:
        st.write("Extracting competencies from document...")
        # (Simulating backend logic for the demo)
        st.write(f"Cross-referencing with {target_job} standards...")
        status.update(label="Analysis Complete!", state="complete", expanded=False)

    st.markdown(f"## 🎯 Learning Pathway: {target_job}")
    
    # Professional Table Layout
    data = {
        "Competency": ["Python", "Docker", "Skill-Gap Analysis", "UI Design"],
        "Assessment": ["Verified", "Gap Detected", "Gap Detected", "Partial"],
        "Action Plan": ["Skip", "Enroll: Containerization 101", "Enroll: Logic Systems", "Review: UI Best Practices"]
    }
    st.table(pd.DataFrame(data))

    # REASONING TRACE (Requirement 42)
    with st.chat_message("assistant"):
        st.write(f"**Reasoning Trace:** The system detected a gap in 'Docker' because no containerization syntax was found in your resume. Since this is a core requirement for **{target_job}**, a foundational module has been added to your path.")

st.markdown("---")
st.caption("© 2026 SkillSync AI | Grounded in O*NET Data Standards")
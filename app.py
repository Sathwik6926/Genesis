import streamlit as st
from groq import Groq
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize Groq client
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# Streamlit Page Config
st.set_page_config(
    page_title="VidyaGuide AI – Career & Resume Mentor",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 VidyaGuide AI Agent")
st.subheader("Career Planning & Resume Mentor")

st.markdown("""
VidyaGuide transforms **static resumes** into **high-impact professional stories**  
through an interactive *discovery interview* powered by AI.
""")

# Sidebar
st.sidebar.header("🧭 Discovery Interview")
role = st.sidebar.text_input("Target Job Role", placeholder="e.g. Software Engineer")
experience = st.sidebar.selectbox("Experience Level", ["Fresher", "1–3 Years", "3–5 Years", "5+ Years"])
industry = st.sidebar.text_input("Industry", placeholder="e.g. IT, Electronics, Finance")
skills = st.sidebar.text_area("Key Skills", placeholder="Python, SQL, VLSI, Communication...")
projects = st.sidebar.text_area("Projects / Achievements", placeholder="Describe your work or achievements")
goals = st.sidebar.text_area("Career Goals", placeholder="What do you want to achieve in your career?")

generate = st.sidebar.button("🚀 Generate Professional Story")

def generate_resume_story():
    prompt = f"""
You are VidyaGuide AI, a professional career mentor and resume strategist.

Your task:
- Convert raw candidate information into an ATS-optimized professional narrative
- Use strong action verbs
- Align skills with employer expectations
- Keep it concise, impactful, and role-focused

Candidate Details:
Role: {role}
Experience Level: {experience}
Industry: {industry}
Skills: {skills}
Projects/Achievements: {projects}
Career Goals: {goals}

Output Format:
1. Professional Summary (4–5 lines)
2. Key Skills (bullet points)
3. Project / Experience Highlights (bullet points)
4. Career Direction Advice (short paragraph)
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": "You are an expert career mentor and resume writer."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.4,
        max_tokens=900
    )

    return response.choices[0].message.content

# Output Section
if generate:
    if not role or not skills:
        st.warning("⚠️ Please fill at least Target Role and Skills.")
    else:
        with st.spinner("🧠 VidyaGuide is crafting your professional story..."):
            output = generate_resume_story()

        st.success("✅ Professional Story Generated")

        st.markdown("## 📄 ATS-Optimized Resume Content")
        st.write(output)

        st.download_button(
            label="📥 Download as Text",
            data=output,
            file_name="VidyaGuide_Resume_Content.txt",
            mime="text/plain"
        )

# Footer
st.markdown("---")
st.caption("© VidyaGuide AI | Transforming Potential into Professional Success")

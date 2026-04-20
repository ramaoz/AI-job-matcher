import streamlit as st
from ai_logic import analyze

# =========================
# PAGE TITLE
# =========================
st.title("AI Job Matcher with Rama")

# =========================
# INPUT FIELDS
# =========================
cv_input = st.text_area("📄 Paste your CV", height=200)
job_input = st.text_area("💼 Paste Job Description", height=200)

# =========================
# BUTTON
# =========================
if st.button("Analyze"):

    if not cv_input.strip() or not job_input.strip():
        st.warning("⚠️ Please paste both your CV and the job description.")
    else:
        st.write("🔍 Analyzing...")

        result = analyze(cv_input, job_input)

        # =========================
        # MATCH SCORE
        # =========================
        st.subheader("📊 Match Score")
        st.write(f"{result['score']:.2f}%")

        # =========================
        # MATCHING SKILLS
        # =========================
        st.subheader("✅ Matching Skills")
        if result["matching"]:
            st.write(result["matching"])
        else:
            st.write("No strong matches found.")

        # =========================
        # MISSING SKILLS
        # =========================
        st.subheader("❌ Missing Skills")
        if result["missing"]:
            st.write(result["missing"])
        else:
            st.write("You're covering all required skills 🎉")

        # =========================
        # AI FEEDBACK
        # =========================
        st.subheader("🧠 AI Feedback")
        st.write(result["feedback"])

        # =========================
        # COVER LETTER
        # =========================
        if result["cover_letter"]:
            st.subheader("📄 Generated Cover Letter")
            st.write(result["cover_letter"])
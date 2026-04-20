from openai import OpenAI
import json
from dotenv import load_dotenv

# Load API key
load_dotenv()
client = OpenAI()

# =========================
# BASIC GPT CALL
# =========================
def get_completion(prompt):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0
    )
    return response.choices[0].message.content


# =========================
# SKILL EXTRACTION
# =========================
def extract_skills(text):
    prompt = f"""
    Extract all professional and technical skills from the text below.

    Return ONLY valid JSON:
    {{
        "skills": ["skill1", "skill2"]
    }}

    Text:
    {text}
    """

    response = get_completion(prompt)

    try:
        data = json.loads(response)
        return [skill.lower() for skill in data["skills"]]
    except:
        return []


# =========================
# NORMALIZATION
# =========================
def normalize_skill(skill):
    skill = skill.lower().strip()
    return skill


# =========================
# MATCH CHECK
# =========================
def is_match(skill1, skill2):
    prompt = f"""
    Are these two skills the same or equivalent?

    Skill 1: {skill1}
    Skill 2: {skill2}

    Answer only YES or NO.
    """
    return get_completion(prompt).strip().lower() == "yes"


# =========================
# MAIN FUNCTION
# =========================
def analyze(cv_text, job_text):

    cv_skills = extract_skills(cv_text)
    job_skills = extract_skills(job_text)

    cv_clean = [normalize_skill(s) for s in cv_skills]
    job_clean = [normalize_skill(s) for s in job_skills]

    matching = []
    for job_skill in job_clean:
        for cv_skill in cv_clean:
            if is_match(job_skill, cv_skill):
                matching.append(job_skill)
                break

    missing = [s for s in job_clean if s not in matching]

    score = len(matching) / len(job_clean) * 100 if job_clean else 0

    # =========================
    # FEEDBACK
    # =========================
    feedback_prompt = f"""
    You are a career assistant.

    Candidate Skills: {cv_skills}
    Job Requirements: {job_skills}
    Matching Skills: {matching}
    Missing Skills: {missing}

    Give:
    1. Short evaluation
    2. Strengths
    3. Missing skills
    4. Improvement advice
    """

    feedback = get_completion(feedback_prompt)

    # =========================
    # COVER LETTER
    # =========================
    cover_letter = ""
    if score >= 50:
        cover_letter_prompt = f"""
        Write a professional cover letter.

        Candidate Skills: {cv_skills}
        Job Requirements: {job_skills}
        """
        cover_letter = get_completion(cover_letter_prompt)

    return {
        "score": score,
        "matching": matching,
        "missing": missing,
        "feedback": feedback,
        "cover_letter": cover_letter
    }
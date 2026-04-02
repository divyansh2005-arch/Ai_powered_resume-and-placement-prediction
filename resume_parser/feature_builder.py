import re

def build_features(text, skills):

    text = text.lower()

    # ---------------------------
    # CGPA extraction
    # ---------------------------
    cgpa = 7.0
    cgpa_match = re.search(r'(\d\.\d{1,2})\s*(cgpa|gpa)', text)

    if cgpa_match:
        cgpa = float(cgpa_match.group(1))

    gpa = cgpa

    # ---------------------------
    # Internship detection
    # ---------------------------
    internship = 1 if "intern" in text else 0

    # ---------------------------
    # Project count
    # ---------------------------
    project_keywords = ["project", "projects"]
    project_count = sum(text.count(word) for word in project_keywords)

    if project_count == 0:
        project_count = 1

    # ---------------------------
    # Soft skill score
    # ---------------------------
    softskills = ["communication","leadership","teamwork","collaboration"]
    softskill_score = sum(1 for skill in softskills if skill in text)

    if softskill_score == 0:
        softskill_score = 3

    # ---------------------------
    # Extracurricular
    # ---------------------------
    extra_keywords = ["club","volunteer","competition","hackathon"]
    extracurricular = sum(1 for word in extra_keywords if word in text)

    # ---------------------------
    # Academic rating
    # ---------------------------
    academic_rating = int(cgpa)

    # ---------------------------
    # IQ (default)
    # ---------------------------
    iq_score = 100

    features = [
        iq_score,
        gpa,
        cgpa,
        academic_rating,
        internship,
        extracurricular,
        softskill_score,
        project_count
    ]

    return features
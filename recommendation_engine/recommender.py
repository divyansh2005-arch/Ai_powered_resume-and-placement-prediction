def generate_recommendations(skills, text):

    recommendations = []

    # internship check
    if "intern" not in text.lower():
        recommendations.append("Gain internship experience")

    # project check
    if "project" not in text.lower():
        recommendations.append("Add projects to your resume")

    # skill check
    important_skills = ["python", "machine learning", "sql", "data analysis"]

    for skill in important_skills:
        if skill not in text.lower():
            recommendations.append(f"Consider learning {skill}")

    return recommendations
# Job skills dictionary
job_skills = {
    "Data Scientist": ["python", "machine learning", "sql", "statistics", "pandas", "numpy"],
    "ML Engineer": ["python", "tensorflow", "deep learning", "keras"],
    "NLP Engineer": ["python", "nlp", "spacy", "nltk"],
    "Data Analyst": ["python", "pandas", "excel", "visualization"],
    "Frontend Developer": ["html", "css", "javascript", "react"],
    "Backend Developer": ["python", "java", "sql", "api"],
    "Full Stack Developer": ["html", "css", "javascript", "nodejs", "mongodb"],
    "Software Engineer": ["c++", "data structures", "algorithms"],
    "Database Engineer": ["sql", "oracle", "database"],
    "DevOps Engineer": ["docker", "kubernetes", "ci cd", "git"],
    "Cloud Engineer": ["aws", "azure", "cloud computing"],
    "System Administrator": ["linux", "networking", "security"],
    "Mobile Developer": ["android", "java", "flutter"],
    "UI UX Designer": ["figma", "ui", "ux", "design"],
    "Business Analyst": ["excel", "sql", "reporting"]
}

# ✅ Skill gap
def skill_gap(user_skills, job):
    required = job_skills.get(job, [])
    return [s for s in required if s not in user_skills]

# ✅ Score
def calculate_score(user_skills, job):
    required = job_skills.get(job, [])
    if not required:
        return 0
    matched = len([s for s in required if s in user_skills])
    return round((matched / len(required)) * 100)

# ✅ Feedback
def get_feedback(score):
    if score >= 80:
        return "Excellent! You are job-ready for this role."
    elif score >= 60:
        return "Good, but you need to improve a few skills."
    elif score >= 40:
        return "You are at beginner level. Focus on core skills."
    else:
        return "You need strong improvement. Start learning basics."

# ✅ AI Recommendation Bot
learning_resources = {
    "python": "Learn Python (freeCodeCamp / Coursera)",
    "sql": "Practice SQL (LeetCode / HackerRank)",
    "machine learning": "Andrew Ng ML Course",
    "html": "Learn HTML/CSS (W3Schools)",
    "javascript": "Practice JS projects",
}

def recommendation_bot(job, user_skills, missing_skills):
    recommendations = []

    for skill in missing_skills:
        if skill in learning_resources:
            recommendations.append(f"Learn {skill}: {learning_resources[skill]}")
            recommendations.append(f"Build project using {skill}")

    if not recommendations:
        recommendations.append("Start applying for jobs 🚀")

    return recommendations
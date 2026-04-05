import spacy

nlp = spacy.load("en_core_web_sm")

def extract_skills(text):
    skills_list = ["python", "sql", "machine learning", "html", "css", "javascript"]
    found = []
    doc = nlp(text.lower())
    for token in doc:
        if token.text in skills_list:
            found.append(token.text)
    return list(set(found))

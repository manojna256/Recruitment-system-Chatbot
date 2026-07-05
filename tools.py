import os
import re
from vectorstore import load_vectorstore
from config import JD_FOLDER, RESUME_FOLDER
from parser import parse_job_description


def load_job_description():
    """
    Load the job description from the jd folder.
    """

    files = [f for f in os.listdir(JD_FOLDER) if f.endswith(".txt")]

    if not files:
        return ""

    path = os.path.join(JD_FOLDER, files[0])

    with open(path, "r", encoding="utf-8") as file:
        return file.read()


def count_applicants():
    """
    Count the number of resume files.
    """

    resumes = [f for f in os.listdir(RESUME_FOLDER) if f.endswith(".txt")]

    return len(resumes)


def search_candidates(query, k=3):
    """
    Search the vector database for the top matching resumes.
    """

    db = load_vectorstore()

    results = db.similarity_search(query, k=k)

    return results
def get_structured_job_description():
    """
    Load and parse the job description.
    """

    jd = load_job_description()

    return parse_job_description(jd)



def calculate_match_score(job_skills, resume_text):
    """
    Calculate a simple skill match percentage.
    """

    resume = resume_text.lower()

    matched = 0

    for skill in job_skills:
        pattern = r"\b" + re.escape(skill.lower()) + r"\b"
        
        if re.search(pattern, resume):
            matched += 1
        

    if len(job_skills) == 0:
        return 0

    return round((matched / len(job_skills)) * 100, 2)
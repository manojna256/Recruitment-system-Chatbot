CANDIDATE_MATCH_PROMPT = """
You are a Senior HR Recruiter.

The candidate already has a calculated skill match score.

Skill Match Score:
{score}%

Job Description:
{job_description}

Candidate Resume:
{resume}

Write a professional evaluation.

Include:

Candidate Name

Strengths

Weaknesses

Missing Skills

Recommendation

Do NOT calculate another score.
"""
REWRITE_JD_PROMPT = """
You are an experienced HR Manager.

Rewrite the following job description to make it:

- More professional
- Easy to understand
- ATS-friendly
- Well structured

Job Description:

{job_description}
"""
INTERVIEW_QUESTION_PROMPT = """
You are a Senior Technical Interviewer.

Based on the following job description and candidate resume, generate:

1. 5 Technical Questions
2. 3 Scenario-based Questions
3. 2 HR Questions

Job Description:
{job_description}

Candidate Resume:
{resume}
"""

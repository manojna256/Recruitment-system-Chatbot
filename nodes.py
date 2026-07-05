from state import AgentState
from tools import (
    search_candidates,
    count_applicants,
    load_job_description,
    calculate_match_score,
)
from prompts import CANDIDATE_MATCH_PROMPT
from config import GEMINI_API_KEY, MODEL_NAME
from langchain_google_genai import ChatGoogleGenerativeAI
from tools import count_applicants
from prompts import REWRITE_JD_PROMPT
from prompts import INTERVIEW_QUESTION_PROMPT
from tools import load_job_description
from parser import parse_job_description


llm = ChatGoogleGenerativeAI(
    model=MODEL_NAME,
    google_api_key=GEMINI_API_KEY,
    temperature=0.2,
)


def router_node(state: AgentState):
    """
    Decide which action should be executed.
    """

    query = state["user_input"].lower()

    if "count" in query or "how many" in query:
        state["intent"] = "count"

    elif "rewrite" in query:
        state["intent"] = "rewrite"

    elif "interview" in query:
        state["intent"] = "interview"

    elif "rewrite" in query:
        state["intent"] = "rewrite"

    elif "interview" in query:
        state["intent"] = "interview"

    elif (
        "salary" in query
        or "package" in query
        or "ctc" in query
    ):
        state["intent"] = "salary"

    elif (
        "candidate" in query
        or "resume" in query
        or "find" in query
    ):
        state["intent"] = "search"

    elif (
        "confirm" in query
        or "approve" in query
        or query == "yes"
    ):
        state["intent"] = "confirm"
    else:
        state["intent"] = "unknown"

    return state





def count_node(state: AgentState):
    """
    Count resumes without using Gemini.
    """

    total = count_applicants()

    state["response"] = f"There are {total} applicants."

    return state

def search_node(state: AgentState):
    """
    Search resumes and evaluate the best candidates.
    """

    query = state["user_input"]



    docs = search_candidates(query, k=3)



    if docs:
        for i, doc in enumerate(docs, 1):
            print(f"Candidate {i}:")
            print(doc.page_content[:150])
            print("-" * 40)

    state["retrieved_candidates"] = docs
    state["shortlisted_candidates"] = docs

    if not docs:
        state["response"] = "No matching candidates found."
        return state

    jd = state["job_description"]

    summaries = []

    for doc in docs:
        score = calculate_match_score(
            jd.skills,
            doc.page_content,
        )

        prompt = CANDIDATE_MATCH_PROMPT.format(
            score=score,
            job_description=str(jd),
            resume=doc.page_content,
        )

        response = llm.invoke(prompt)
        summaries.append(response.content)

    state["response"] = "\n\n".join(summaries)

    return state



def rewrite_jd_node(state: AgentState):
    """
    Rewrite the job description using Gemini.
    """

    jd = state.get("job_description")

    if jd is None:
        jd = load_job_description()

    prompt = REWRITE_JD_PROMPT.format(
        job_description=jd
    )

    response = llm.invoke(prompt)

    state["response"] = response.content

    return state



def interview_questions_node(state: AgentState):
    """
    Generate interview questions for the best candidate.
    """

    if not state["retrieved_candidates"]:
        state["response"] = "No candidate selected."

        return state

    resume = state["retrieved_candidates"][0].page_content

    jd = state["job_description"]

    prompt = INTERVIEW_QUESTION_PROMPT.format(
        job_description=jd,
        resume=resume,
    )
    

    response = llm.invoke(prompt)

    state["response"] = response.content

    return state
def salary_node(state: AgentState):
    """
    Placeholder for salary lookup.
    """

    state["response"] = (
        "Salary lookup will use Tavily API in production."
    )

    return state
def confirm_shortlist_node(state: AgentState):

    if state["confirmed"]:

        state["response"] += (
            "\n\nShortlist confirmed."
        )

    else:

        state["response"] += (
            "\n\nWaiting for recruiter confirmation."
        )

    return state
def fallback_node(state: AgentState):

    state["response"] = (
        "Sorry, I couldn't understand your request."
    )

    return state



def load_jd_node(state: AgentState):
    """
    Load and parse the job description once.
    """

    jd_text = load_job_description()

    state["job_description"] = parse_job_description(jd_text)

    return state
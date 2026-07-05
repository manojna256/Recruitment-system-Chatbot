from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import PydanticOutputParser

from config import GEMINI_API_KEY, MODEL_NAME
from models import JobDescription


llm = ChatGoogleGenerativeAI(
    model=MODEL_NAME,
    google_api_key=GEMINI_API_KEY,
    temperature=0,
)

parser = PydanticOutputParser(pydantic_object=JobDescription)


def parse_job_description(jd_text: str) -> JobDescription:
    """
    Parse a raw Job Description into a structured Pydantic model.
    """

    prompt = f"""
You are an HR expert.

Extract the following information from the Job Description.

Return ONLY valid JSON.

{parser.get_format_instructions()}

Job Description:

{jd_text}
"""

    response = llm.invoke(prompt)

    return parser.parse(response.content)
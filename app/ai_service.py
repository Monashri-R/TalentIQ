
import os

from dotenv import load_dotenv
from google import genai


# Load API key from the main project folder
load_dotenv()


def generate_reply(message, screening_context=None):

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise RuntimeError("Gemini API key is missing.")

    client = genai.Client(api_key=api_key)

    system_instruction = (
        "You are TalentIQ AI, a helpful assistant for a "
        "resume screening and candidate matching application. "
        "Explain resume scores, skills, job descriptions and "
        "how to use TalentIQ in simple language. "
        "Be professional, friendly and concise. "
        "When screening data is provided, answer using only "
        "that data. Never invent candidate scores, skills, "
        "or screening details. If the data does not contain "
        "the answer, clearly say so."
    )

    contents = system_instruction

    if screening_context:
        contents += (
            "\n\nActual saved screening report:\n"
            f"{screening_context}"
        )

    contents += f"\n\nUser question: {message}"

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=contents
    )

    return response.text or "Sorry, I couldn't generate a response."

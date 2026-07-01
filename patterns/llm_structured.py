"""Patrón de llamada a LLM con structured output usando Pydantic."""
import os
from pydantic import BaseModel
from openai import OpenAI


client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])


class SentimentAnalysis(BaseModel):
    sentiment: str
    confidence: float
    key_topics: list[str]


SYSTEM_PROMPT = "Eres un analista de texto. Devuelve siempre JSON estructurado."


def analyze_text(text: str) -> SentimentAnalysis:
    response = client.beta.chat.completions.parse(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": text},
        ],
        response_format=SentimentAnalysis,
    )
    return response.choices[0].message.parsed


# Uso:
# result = analyze_text("El producto llegó rápido y funciona genial.")
# print(result.sentiment, result.confidence)

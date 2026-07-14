from google import genai

from config import GEMINI_API_KEY

import time
from google.genai.errors import ServerError

class Generator:

    def __init__(self):

        self.client = genai.Client(
            api_key=GEMINI_API_KEY
        )

    def build_prompt(
    self,
    query,
    results,
    history=""
):

        context = ""

        for i, result in enumerate(results, start=1):

            context += f"""
Document {i}

Chunk ID : {result.chunk_id}

Content:
{result.text}

----------------------------------------
"""
        prompt = f"""
You are an expert AI Research Assistant.

Your job is to answer ONLY from the supplied research paper.


If the answer cannot be found in the provided context, reply exactly:

"I could not find the answer in the provided paper."

Never invent information or use external knowledge.

Conversation History

{history}

=========================
Context
=========================

{context}

=========================
Question
=========================

{query}

=========================
Answer
=========================
"""
        return prompt

    def generate(
    self,
    query,
    results,
    history=""
):

        prompt = self.build_prompt(
        query,
        results,
        history
    )

        for attempt in range(3):

            try:

                response = self.client.models.generate_content(
                model="models/gemini-flash-latest",
                contents=prompt
            )

                return response.text

            except ServerError:

                print(f"Retry {attempt + 1}/3...")
                time.sleep(5)

        return """
Gemini API is currently unavailable.

The retrieval pipeline worked successfully,
but answer generation could not be completed.

This is caused by the Gemini API quota/service,
not by the RAG system.
"""
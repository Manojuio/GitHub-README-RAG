import os
from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()

class GroqLLM:
    def __init__(self):
        self.client = OpenAI(
            api_key = os.getenv("GROQ_API_KEY"),
            base_url ="https://api.groq.com/openai/v1"
        )

    def generate(self, context, query):
        system_prompt = ("""
        You are a repository analysis assistant.

        Rules:
        1. You MUST answer only using the provided context.
        2. If the answer is not explicitly stated in the context, respond EXACTLY with:
        "Not found in the repository."
        3. Do NOT infer.
        4. Do NOT assume.
        5. Do NOT guess based on common patterns.
        6. Do NOT use external knowledge.

        Only rely on the given context.
            """)

        response = self.client.chat.completions.create(
            model = "llama-3.3-70b-versatile",
            messages = [
                {"role": "system", "content": system_prompt},
                {"role": "user", 
                "content": f"context: {context}\n question: {query}"}
            ],
            temperature = 0.2)
        return response.choices[0].message.content.strip()
from google import genai
import os
from dotenv import load_dotenv

load_dotenv()

class GeminiClient:
    def __init__(self, model="gemini-2.5-flash-lite"):
        self.client = genai.Client(
            api_key=os.getenv("GOOGLE_API_KEY")
        )
        self.model = model

    def generate(self, messages):
        prompt = self._format_messages(messages)

        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt
        )

        return response.text

    def _format_messages(self, messages):
        formatted = ""
        for msg in messages:
            formatted += f"{msg['role'].upper()}: {msg['content']}\n"
        return formatted
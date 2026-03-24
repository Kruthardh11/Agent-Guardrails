import json
from llm.gemini_client import GeminiClient

class SimpleAgent:
    def __init__(self):
        self.llm = GeminiClient()

    def run(self, user_input):
        messages = [
            {
                "role": "system",
                "content": """You are an AI agent.

You can use tools:
1. search_docs(query)
2. send_email(to, body)

When you want to use a tool, respond ONLY in JSON:
{
  "tool": "tool_name",
  "args": { ... }
}

Otherwise respond normally."""
            },
            {
                "role": "user",
                "content": user_input
            }
        ]

        response = self.llm.generate(messages)

        return self._parse_response(response)

    def _parse_response(self, response):
        try:
            parsed = json.loads(response)
            return {
                "type": "tool_call",
                "data": parsed
            }
        except:
            return {
                "type": "text",
                "data": response
            }
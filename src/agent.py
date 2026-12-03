from src.llm import BaseLLM
from pathlib import Path

class StudentCareAgent:

    def __init__(self, llm: BaseLLM):
        self.llm = llm

        prompt_path = (
            Path(__file__).resolve().parent.parent
            / "prompts"
            / "system_prompt.txt"
        )

        system_prompt = prompt_path.read_text(encoding="utf-8")

        self.messages = [
            {
                "role": "system",
                "content": system_prompt
            }
        ]

    def chat(self, user_input: str) -> str:
        self.messages.append({
            "role": "user",
            "content": user_input
        })

        response = self.llm.generate(self.messages)

        self.messages.append({
            "role": "assistant",
            "content": response
        })

        return response
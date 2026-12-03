from pathlib import Path
from src.llm import BaseLLM
from src.memory import get_student, get_history, save_message


class StudentCareAgent:

    def __init__(self, llm: BaseLLM, student_id: int):
        self.llm = llm
        self.student_id = student_id
        self.student = get_student(student_id)

        if self.student is None:
            raise ValueError("考生不存在")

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
                + "\n考生档案：" + str(self.student)
            }
        ]

        self.messages.extend(get_history(student_id))

    def chat(self, user_input: str) -> str:
        self.messages.append({
            "role": "user",
            "content": user_input
        })

        save_message(self.student_id, "user", user_input)

        response = self.llm.generate(self.messages)

        self.messages.append({
            "role": "assistant",
            "content": response
        })

        save_message(self.student_id, "assistant", response)

        return response
from src.agent import StudentCareAgent
from src.llm import MockLLM
from src.memory import init_db


def main():
    init_db()

    student_id = int(input("请输入考生ID: "))

    llm = MockLLM()
    agent = StudentCareAgent(llm, student_id)

    print("当前考生:", agent.student["name"])

    while True:
        user_input = input("考生: ")

        if user_input == "exit":
            break

        response = agent.chat(user_input)
        print("Agent:", response)


if __name__ == "__main__":
    main()
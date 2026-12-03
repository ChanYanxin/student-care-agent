from src.agent import StudentCareAgent
from src.llm import MockLLM


def main():
    llm = MockLLM()
    agent = StudentCareAgent(llm)

    while True:
        user_input = input("考生: ")

        if user_input == "exit":
            break

        response = agent.chat(user_input)
        print("Agent:", response)


if __name__ == "__main__":
    main()
from agent.core import Agent


def main():

    agent = Agent()

    print("Personal AI Assistant")
    print("Type 'exit' or 'quit' to stop.")
    print("-" * 35)

    while True:

        try:
            user_input = input("\nYou: ").strip()

            if user_input.lower() in ("exit", "quit"):
                print("Goodbye!")
                break

            if not user_input:
                continue

            response = agent.chat(user_input)

            if response:
                print(f"\nAssistant: {response}")
                agent.show_token_usage()

        except (KeyboardInterrupt, EOFError):
            
            print("\nGoodbye!")
            break


if __name__ == "__main__":
    main()
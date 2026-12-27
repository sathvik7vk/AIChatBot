from app.chat.conversation import Conversation
from app.llm.model import generate_response


def main():

    conversation = Conversation()

    print("My AI Assistant")
    print("Type 'exit' to quit.")

    while True:

        user_input = input("\nYou: ")

        if user_input.lower() == "exit":
            break

        conversation.add_user_message(user_input)

        print("\nAI: ", end="", flush=True)

        response_parts = []

        for chunk in generate_response(
            conversation.get_messages()
        ):
            print(chunk, end="", flush=True)
            response_parts.append(chunk)

        response = "".join(response_parts)

        print()

        conversation.add_assistant_message(response)


if __name__ == "__main__":
    main()
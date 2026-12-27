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

        response = generate_response(
            conversation.get_messages()
        )

        conversation.add_assistant_message(response)

        print("\nAI:", response)


if __name__ == "__main__":
    main()

    
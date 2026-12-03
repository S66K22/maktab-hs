from src import ConversationMemory

from src import get_response


def main():
    history = ConversationMemory()

    print("Chatbot is working ...")
    print("Enter '/exit' to exit.")
    print("Enter your message.")

    while True:
        message = input("You:  ")
        if message.strip().lower() == "/exit":
            print("goodbye")
            break

        history.add("user", message)
        response = get_response(message)
        print(response)
        history.add("assistant", response)


if __name__ == "__main__":
    main()

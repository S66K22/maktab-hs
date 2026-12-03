def get_response(message: str) -> str:
    message = message.lower().strip()

    if not message:
        return "please enter a message"

    if message == "hello":
        return "Bot: Hello how can i help you?"
    elif "reset my password" in message:
        return "Bot: open settings go to security and selecet reset password."
    elif "contact support" in message:
        return "Bot: you can contact support through the help center."
    elif message == "thanks":
        return "Bot: you are welcome"
    elif "shorter" in message:
        return shorter(message)
    #     last_response = memory.last_assistant_measage()
    # if last_response is None:
    #     return "wich answer"
    # return "Bot: Settings → Security → Reset Password."
    else:
        return "Bot: sorry i did not understand your message"


def get_request(message: str) -> str:
    message = message.lower().strip()
    return message


def shorter(message: str) -> str:
    """
    TODO: complate function
    """
    return "Bot: Settings → Security → Reset Password."

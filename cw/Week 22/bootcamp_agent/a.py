from src.history import ConversationMemory

from src.chatbot import get_response

history = ConversationMemory(max_message=6)

for i in range(8):
    history.add("user", f"message{i}")
assert len(history.message) == 6
assert history.recent()[0]

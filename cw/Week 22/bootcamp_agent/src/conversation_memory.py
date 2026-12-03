class ConversationMemory:
    def __init__(self, max_messages=6) -> None:
        if max_messages <= 0:
            raise ValueError("max_messages must be positive")

        self._max_messages = max_messages
        self._messages = []

    @property
    def messages(self) -> list:
        return self._messages

    def get_sub_messages(self, start: int, end: int) -> list:
        if (
            type(start) is int
            and type(end) is int
            and isinstance(start, int)
            and isinstance(end, int)
        ):
            if start < -1 or start > len(self._messages):
                raise IndexError("Index is out of bound")

            if end < -1 or end > len(self._messages):
                raise IndexError("Index is out of bound")

            if start >= end:
                raise IndexError("Start must be less than end")

            return self._messages[start:end]

        raise ValueError("Not supported idx type")

    def add(self, role, content) -> None:
        message = {"role": role, "content": content}
        self._messages.append(message)
        self.clear()

    def recent(self) -> dict:
        return self._messages[-1]

    def last_assistant_message(self) -> dict:
        for message in reversed(self._messages):
            if message["role"] == "assistant":
                return message
        return {}

    def clear(self) -> None:
        self._messages = self._messages[-self._max_messages :]

    def reset(self) -> None:
        self._messages.clear()

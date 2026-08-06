from collections import deque


class MemoryService:
    """
    Simple in-memory conversation history.

    Later this will be replaced with Redis.
    """

    def __init__(self, max_messages: int = 20):

        self.history = deque(maxlen=max_messages)

    def add_user_message(self, message: str):

        self.history.append(
            {
                "role": "user",
                "content": message,
            }
        )

    def add_assistant_message(self, message: str):

        self.history.append(
            {
                "role": "assistant",
                "content": message,
            }
        )

    def get_history(self):

        return list(self.history)

    def clear(self):

        self.history.clear()
        
    def get_conversation(self) -> str:
        """
        Return the conversation as formatted text.
        """

        return "\n".join(
            f"{message['role']}: {message['content']}"
            for message in self.history
        )
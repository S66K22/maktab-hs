import unittest

from src.conversation_memory import ConversationMemory

# pytest tests/ -v

class TestConversationMemory(unittest.TestCase):

    def setUp(self):
        """Create a fresh object before each test."""
        self.memory = ConversationMemory()

    def test_initialization(self):
        self.assertEqual(self.memory.messages, [])

    def test_add_message(self):
        self.memory.add("user", "Hello")

        expected = [{"role": "user", "content": "Hello"}]

        self.assertEqual(self.memory.messages, expected)

    def test_add_multiple_messages(self):
        self.memory.add("user", "Hello")
        self.memory.add("assistant", "Hi!")

        self.assertEqual(len(self.memory.messages), 2)

    def test_recent_message(self):
        self.memory.add("user", "Hello")
        self.memory.add("assistant", "Hi!")

        expected = {"role": "assistant", "content": "Hi!"}

        self.assertEqual(self.memory.recent(), expected)

    def test_last_assistant_message(self):
        self.memory.add("user", "Hello")
        self.memory.add("assistant", "Hi!")
        self.memory.add("user", "How are you?")
        self.memory.add("assistant", "I'm fine.")

        expected = {"role": "assistant", "content": "I'm fine."}

        self.assertEqual(self.memory.last_assistant_message(), expected)

    def test_no_assistant_message(self):
        self.memory.add("user", "Hello")

        self.assertEqual(self.memory.last_assistant_message(), {})

    def test_get_sub_messages(self):
        self.memory.add("user", "Message 1")
        self.memory.add("assistant", "Message 2")
        self.memory.add("user", "Message 3")

        expected = [
            {"role": "assistant", "content": "Message 2"},
        ]

        self.assertEqual(self.memory.get_sub_messages(1, 2), expected)

    def test_reset(self):
        self.memory.add("user", "Hello")
        self.memory.add("assistant", "Hi!")

        self.memory.reset()

        self.assertEqual(self.memory.messages, [])

    def test_max_messages(self):
        memory = ConversationMemory(max_messages=3)

        for i in range(5):
            memory.add("user", f"Message {i}")

        self.assertEqual(len(memory.messages), 3)
        self.assertEqual(memory.messages[0]["content"], "Message 2")

    def test_invalid_start_index(self):
        with self.assertRaises(IndexError):
            self.memory.get_sub_messages(-2, 1)

    def test_invalid_end_index(self):
        with self.assertRaises(IndexError):
            self.memory.get_sub_messages(0, 10)


if __name__ == "__main__":
    unittest.main()

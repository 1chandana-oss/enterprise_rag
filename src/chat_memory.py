class ChatMemory:

    def __init__(self, max_history=5):

        self.max_history = max_history
        self.history = []

    def add(self, role, message):

        self.history.append(
            {
                "role": role,
                "message": message
            }
        )

        if len(self.history) > self.max_history * 2:
            self.history = self.history[-self.max_history * 2:]

    def get_history(self):

        conversation = ""

        for item in self.history:

            conversation += f"{item['role']}:\n"

            conversation += item["message"]

            conversation += "\n\n"

        return conversation

    def clear(self):

        self.history = []
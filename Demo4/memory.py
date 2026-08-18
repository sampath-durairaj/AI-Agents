class Memory:
    def __init__(self):
        self.history =[]

    def remember(self, role:str, content : str):
        self.history.append({"role": role, "content": content})

    def recall(self, last_n=3):
        return self.history[-last_n]

    def clear(self):
        self.history =[]
class SessionMemory:
    def __init__(self):
        self.messages =[]

    def add(self, role:str, content:str):
        self.messages.append({"role": role, "content":content})

    def recall(self, limits=5):
        return self.messages[-limits]

    def clear(self):
        self.messages=[]
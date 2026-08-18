class ContextManager:
    """ Simplified context manager protocol (MCP) context manager"""

    def __init__(self):
        self.context =[]

    def set(self,key:str, value : str):
        self.context[key] = value

    def get(self, key:str):
        return self.context.get(key)

    def all(self):
        return self.context

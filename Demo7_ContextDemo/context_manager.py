class ContextManager:
    """ simulate a MCP style structured context manager """

    def __init__(self):
        self.context = {}

    def update_context(self, key:str, value:str):
        """ Add or update exiting data """
        self.context[key] = value
        return f"Context updated: {key} = {value}"

    def get_context(self, key:str):
        """ Retrive contenxt value for the Key """
        return self.context.get(key, "no context found for this key")

    def clear_context(self):
        """ Clear all stored context """
        self.context = {}

    def show_context(self):
        """ Return current content as a dictonary"""
        return self.context

    
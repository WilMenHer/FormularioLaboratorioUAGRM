class Herramienta:
    def __init__(self, tool_code, tool_name):
        self.tool_code = tool_code
        self.tool_name = tool_name
    
    def to_dic(self):
        return {
            "Código" : self.tool_code,
            "Nombre" : self.tool_name
        }

    def __str__(self):
        return f"{self.tool_name} ({self.tool_code})"
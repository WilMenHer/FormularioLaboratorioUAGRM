from usser import Usser
from herramienta import Herramienta
class Prestamo:
    def __init__(self, usser: Usser, tool: Herramienta, materia: str, date: str):
        self.usser = usser
        self.tool = tool
        self.materia = materia
        self.date = date


    def to_dict(self):
        return {
            'Codigo Estudiante': self.usser.usser_code,
            'Nombre': self.usser.usser_name,
            'Telefono': self.usser.phone,
            'Materia': self.materia,
            'Fecha': self.date,
            'Equipo': self.tool.tool_code,
            'Código Equipo': self.tool.tool_name
        }
        
    def __Str__(self):
        return f"Prestamo de {self.tool_name} a {self.usser.usser_name} para {self.materia} el {self.date}"    
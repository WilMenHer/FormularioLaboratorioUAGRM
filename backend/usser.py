class Usser:
    def __init__(self, usser_code, usser_name, phone, CI, career):
        self.usser_code = usser_code
        self.usser_name = usser_name
        self.phone = phone
        self.CI = CI
        self.career = career

    def to_dict(self):
        return {
            "Código":self.usser_code,
            "Nombre":self.usser_name,
            "Celular":self.phone,
            "CI":self.CI,
            "Carrera":self.career
        }
    
    def __str__(self):
        return f"{self.usser_name} ({self.usser_code}) - {self.career}" # Retorno de str formateada para no imprimir el código del objeto, sino su contenido
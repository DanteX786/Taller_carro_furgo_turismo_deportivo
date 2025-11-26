class vehiculo:
    def __init__(self, matricula, marca, modelo):
        self.matricula = matricula
        self.marca = marca
        self.modelo = modelo

    def mostrar_datos(self):
        return f"matrícula: {self.matricula} | marca: {self.marca} | modelo: {self.modelo}"

    def __str__(self):
        return self.mostrar_datos()

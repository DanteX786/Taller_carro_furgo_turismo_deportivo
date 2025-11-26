class carro:
    def __init__(self, marca, color, velocidad_maxima):
        self.marca = marca
        self.color = color
        self.velocidad = 0
        self.velocidad_maxima = velocidad_maxima
        self.encendido= False
        
    def encender(self):
        if not self.encendido:
            self.encendido = True
            return f"El {self.marca} esta encendido"
        return f"el{self.marca} ya estaba encendido"

    def acelerar(self, aumento):
        if not self.encendido:
            return f"No puedes acelerar, prendalo papi"
        if self.velocidad + aumento <= self.velocidad_maxima:
            self.velocidad += aumento
        else:     
            self.velocidad = self.velocidad_maxima   
        return f"velocidad actual: {self.velocidad} km/h"

    def frenar(self):
        self.velocidad = 0
        return f"el {self.marca} se ha detenido"

    def __str__(self):
        return f"carro {self.marca} de color {self.color}"
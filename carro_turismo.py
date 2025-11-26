from carro_padre import carro

class carro_gran_turismo(carro):
    def __init__(self,marca,color,velocidad_maxima,modo_deportivo):
        super().__init__(marca, color, velocidad_maxima)
        self.modo_deportivo = modo_deportivo
        

    def activar_depo(self):
        if not self.encendido:
            return f"No puedes activar el modo deportivo con el carro apagado"
        if not self.modo_deportivo:
            self.modo_deportivo = True
            self.velocidad_maxima += 50
            return f"Modo deportivo activado. Velocidad maxima ahora es {self.velocidad_maxima} km/h"
        return f"El modo deportivo ya estaba activado"

    def desactivar_depo(self):
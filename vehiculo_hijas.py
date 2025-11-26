from vehiculo import vehiculo


class vehiculo_turismo(vehiculo):
    def __init__(self, matricula, marca, modelo, numero_puertas):
        super().__init__(matricula, marca, modelo)
        self.numero_puertas = numero_puertas

    def mostrar_datos(self):
        mensaje_base = super().mostrar_datos()
        return f"{mensaje_base} | tipo: turismo | puertas: {self.numero_puertas}"

    def __str__(self):
        return self.mostrar_datos()


class vehiculo_deportivo(vehiculo):
    def __init__(self, matricula, marca, modelo, cilindrada):
        super().__init__(matricula, marca, modelo)
        self.cilindrada = cilindrada

    def mostrar_datos(self):
        mensaje_base = super().mostrar_datos()
        return f"{mensaje_base} | tipo: deportivo | cilindrada: {self.cilindrada} cc"

    def __str__(self):
        return self.mostrar_datos()


class vehiculo_furgoneta(vehiculo):
    def __init__(self, matricula, marca, modelo, carga):
        super().__init__(matricula, marca, modelo)
        self.carga = carga

    def mostrar_datos(self):
        mensaje_base = super().mostrar_datos()
        return f"{mensaje_base} | tipo: furgoneta | carga: {self.carga} kg"

    def __str__(self):
        return self.mostrar_datos()

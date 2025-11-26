from vehiculo_hijas import vehiculo_turismo, vehiculo_deportivo, vehiculo_furgoneta


vehiculo_1 = vehiculo_turismo("AAA111", "Toyota", "Corolla", 4)
vehiculo_2 = vehiculo_deportivo("BBB222", "Ferrari", "F8", 3900)
vehiculo_3 = vehiculo_furgoneta("CCC333", "Ford", "Transit", 1200)

lista_vehiculos = [vehiculo_1, vehiculo_2, vehiculo_3]

for v in lista_vehiculos:
    print(v.mostrar_datos())


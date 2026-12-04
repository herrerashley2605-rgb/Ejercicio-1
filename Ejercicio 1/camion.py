# Importar la clase principal
from vehiculo import Vehiculo


# Clase hija Camion
class Camion(Vehiculo):

    # Constructor
    def __init__(self, marca, modelo, peso=8000):
        super().__init__(marca, modelo)
        self.peso = peso

    # Sobrescribir el metodo acelerar
    def acelerar(self, turbo=False, terreno="normal"):

        incremento = 5

        if turbo:
            incremento += 2

        if terreno == "montanoso":
            incremento -= 2
        elif terreno == "descendente":
            incremento += 2

        self.velocidad_actual += incremento

        print(f"{self.marca} {self.modelo} is accelerating slowly.")
        print(f"Current speed: {self.velocidad_actual} km/h")

    # Sobrescribir el metodo detener
    def detener(self):
        self.velocidad_actual = 0
        print(f"{self.marca} {self.modelo} has stopped.")

    # Mostrar informacion del camion
    def obtener_informacion(self):
        super().obtener_informacion()
        print(f"Weight: {self.peso} kg")
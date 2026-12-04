
# Importar la clase principal
from vehiculo import Vehiculo


# Clase hija Moto
class Moto(Vehiculo):

    # Constructor
    def __init__(self, marca, modelo):
        super().__init__(marca, modelo)
        self.estabilidad = "Media"

    # Sobrescribir el metodo acelerar
    def acelerar(self, turbo=False, terreno="normal"):

        incremento = 20

        if turbo:
            incremento += 10

        if terreno == "montanoso":
            incremento -= 5
        elif terreno == "descendente":
            incremento += 5

        self.velocidad_actual += incremento

        print(f"{self.marca} {self.modelo} is accelerating quickly.")
        print(f"Current speed: {self.velocidad_actual} km/h")

    # Sobrescribir el metodo detener
    def detener(self):
        self.velocidad_actual = 0
        print(f"{self.marca} {self.modelo} has stopped.")

    # Mostrar informacion
    def obtener_informacion(self):
        super().obtener_informacion()
        print(f"Stability: {self.estabilidad}")


# Importar la clase principal
from vehiculo import Vehiculo


# Clase hija AutoElectrico
class AutoElectrico(Vehiculo):

    # Constructor
    def __init__(self, marca, modelo, energia=100):
        super().__init__(marca, modelo)
        self.energia = energia

    # Sobrescribir el metodo acelerar
    def acelerar(self, turbo=False, terreno="normal"):

        incremento = 5

        if turbo:
            incremento += 5

        if terreno == "montanoso":
            incremento -= 2
        elif terreno == "descendente":
            incremento += 2

        if self.energia > 0:
            self.velocidad_actual += incremento
            self.energia -= 5

            if self.energia < 0:
                self.energia = 0

            print(f"{self.marca} {self.modelo} is accelerating.")
            print(f"Current speed: {self.velocidad_actual} km/h")
            print(f"Remaining energy: {self.energia}%")

        else:
            print("The battery is empty.")

    # Sobrescribir el metodo detener
    def detener(self):
        self.velocidad_actual = 0
        print(f"{self.marca} {self.modelo} has stopped.")

    # Mostrar informacion
    def obtener_informacion(self):
        super().obtener_informacion()
        print(f"Battery: {self.energia}%")

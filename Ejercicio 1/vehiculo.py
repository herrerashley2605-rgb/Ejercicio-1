
# Clase principal Vehiculo

class Vehiculo:

    # Constructor: inicializa los atributos
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo
        self.velocidad_actual = 0

    # Metodo acelerar con parametros opcionales
    def acelerar(self, turbo=False, terreno="normal"):

        incremento = 10

        # Aceleracion adicional con turbo
        if turbo:
            incremento += 10

        # Modificar aceleracion segun el terreno
        if terreno == "montanoso":
            incremento -= 5
        elif terreno == "descendente":
            incremento += 5

        self.velocidad_actual += incremento

        print(f"{self.marca} {self.modelo} acelero.")
        print(f"Velocidad actual: {self.velocidad_actual} km/h")

    # Metodo para detener el vehiculo
    def detener(self):
        self.velocidad_actual = 0
        print(f"{self.marca} {self.modelo} se ha detenido.")

    # Metodo para mostrar informacion
    def obtener_informacion(self):
        print("Vehicle information")
        print(f"Brand: {self.marca}")
        print(f"Model: {self.modelo}")
        print(f"Current speed: {self.velocidad_actual} km/h")

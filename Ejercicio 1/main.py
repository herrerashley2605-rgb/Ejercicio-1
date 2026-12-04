# Importar las clases
from vehiculo import Vehiculo
from auto_electrico import AutoElectrico
from moto import Moto
from camion import Camion


# Crear objetos de diferentes tipos
vehiculos = [
    Vehiculo("Toyota", "Corolla"),
    AutoElectrico("Tesla", "Model 3"),
    Moto("Yamaha", "MT-07"),
    Camion("Volvo", "FH")
]


# Recorrer la lista y aplicar los mismos metodos
for vehiculo in vehiculos:

    print("\n-----------------------------")

    vehiculo.obtener_informacion()

    print("\nAccelerating:")
    vehiculo.acelerar()

    print("\nStopping:")
    vehiculo.detener()
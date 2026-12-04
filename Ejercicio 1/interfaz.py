# Importar librerias
import tkinter as tk
from contextlib import redirect_stdout
from io import StringIO

# Importar las clases
from vehiculo import Vehiculo
from auto_electrico import AutoElectrico
from moto import Moto
from camion import Camion


# Crear los vehiculos
vehiculos = [
    Vehiculo("Toyota", "Corolla"),
    AutoElectrico("Tesla", "Model 3"),
    Moto("Yamaha", "MT-07"),
    Camion("Volvo", "FH")
]


# Funcion para mostrar resultados
def ejecutar_accion(vehiculo, accion):

    resultado = StringIO()

    with redirect_stdout(resultado):

        if accion == "Accelerate":
            vehiculo.acelerar()

        elif accion == "Turbo":
            vehiculo.acelerar(True)

        elif accion == "Mountain":
            vehiculo.acelerar(False, "montanoso")

        elif accion == "Downhill":
            vehiculo.acelerar(False, "descendente")

        elif accion == "Stop":
            vehiculo.detener()

        elif accion == "Information":
            vehiculo.obtener_informacion()

    output.insert(tk.END, resultado.getvalue() + "\n")
    output.see(tk.END)

    resultado = StringIO()

    with redirect_stdout(resultado):
        if accion == "Accelerate":
            vehiculo.acelerar()
        elif accion == "Stop":
            vehiculo.detener()
        elif accion == "Information":
            vehiculo.obtener_informacion()

    output.insert(tk.END, resultado.getvalue() + "\n")
    output.see(tk.END)


# Crear ventana principal
ventana = tk.Tk()
ventana.title("Smart Vehicle System")
ventana.geometry("600x500")

# Titulo
titulo = tk.Label(
    ventana,
    text="SMART VEHICLE SYSTEM",
    font=("Arial", 18, "bold")
)
titulo.pack(pady=15)

# Crear botones para cada vehiculo
for vehiculo in vehiculos:

    nombre = f"{vehiculo.marca} {vehiculo.modelo}"

    tk.Label(
        ventana,
        text=nombre,
        font=("Arial", 12, "bold")
    ).pack()

    tk.Button(
        ventana,
        text="Accelerate",
        command=lambda v=vehiculo: ejecutar_accion(v, "Accelerate")
    ).pack()

    tk.Button(
        ventana,
        text="Turbo",
        command=lambda v=vehiculo: ejecutar_accion(v, "Turbo")
    ).pack()

    tk.Button(
        ventana,
        text="Mountain Terrain",
        command=lambda v=vehiculo: ejecutar_accion(v, "Mountain")
    ).pack()

    tk.Button(
        ventana,
        text="Downhill Terrain",
        command=lambda v=vehiculo: ejecutar_accion(v, "Downhill")
    ).pack()

    tk.Button(
        ventana,
        text="Stop",
        command=lambda v=vehiculo: ejecutar_accion(v, "Stop")
    ).pack(pady=5)

    tk.Button(
        ventana,
        text="Information",
        command=lambda v=vehiculo: ejecutar_accion(v, "Information")
    ).pack(pady=5)


# Area para mostrar resultados
output = tk.Text(ventana, height=10, width=65)
output.pack(pady=10)

# Ejecutar interfaz
ventana.mainloop()

import tkinter as tk
from tkinter import ttk

from vehiculo import Vehiculo
from auto_electrico import AutoElectrico
from moto import Moto
from camion import Camion


class InterfazVehiculos:

    def __init__(self, ventana):
        self.ventana = ventana
        self.ventana.title("Intelligent Vehicle System")
        self.ventana.geometry("600x500")

        self.vehiculos = [
            Vehiculo("Toyota", "Corolla"),
            AutoElectrico("Tesla", "Model 3"),
            Moto("Yamaha", "MT-07"),
            Camion("Volvo", "FH")
        ]

        titulo = tk.Label(
            ventana,
            text="INTELLIGENT VEHICLE SYSTEM",
            font=("Arial", 16, "bold")
        )
        titulo.pack(pady=15)

        tk.Label(
            ventana,
            text="Select a vehicle:"
        ).pack()

        self.seleccion = ttk.Combobox(
            ventana,
            values=[
                f"{v.marca} {v.modelo}" for v in self.vehiculos
            ],
            state="readonly"
        )
        self.seleccion.pack(pady=10)
        self.seleccion.current(0)
        
        tk.Label(ventana, text="Turbo:").pack()
        self.turbo = tk.BooleanVar(value=False)
        
        tk.Checkbutton(
              ventana,
              text="Activate turbo",
              variable=self.turbo
              ).pack()
        
        tk.Label(ventana, text="Terrain:").pack()
        self.terreno = ttk.Combobox(
              ventana,
              values=["normal", "montanoso", "descendente"],
              state="readonly")
        
        self.terreno.pack(pady=5)
        self.terreno.current(0)
        tk.Button(
            ventana,
            text="Show Information",
            command=self.mostrar_informacion
        ).pack(pady=5)

        tk.Button(
            ventana,
            text="Accelerate",
            command=self.acelerar
        ).pack(pady=5)

        tk.Button(
            ventana,
            text="Stop",
            command=self.detener
        ).pack(pady=5)

        self.resultado = tk.Text(
            ventana,
            height=12,
            width=65
        )
        self.resultado.pack(pady=15)

    def obtener_vehiculo(self):
        return self.vehiculos[self.seleccion.current()]

    def mostrar_informacion(self):
        vehiculo = self.obtener_vehiculo()

        self.resultado.delete("1.0", tk.END)
        self.resultado.insert(
            tk.END,
            f"Brand: {vehiculo.marca}\n"
            f"Model: {vehiculo.modelo}\n"
            f"Current speed: {vehiculo.velocidad_actual} km/h\n"
        )

        if isinstance(vehiculo, AutoElectrico):
            self.resultado.insert(
                tk.END, f"Battery: {vehiculo.energia}%\n"
            )
        elif isinstance(vehiculo, Moto):
            self.resultado.insert(
                tk.END, f"Stability: {vehiculo.estabilidad}\n"
            )
        elif isinstance(vehiculo, Camion):
            self.resultado.insert(
                tk.END, f"Weight: {vehiculo.peso} kg\n"
            )
            def acelerar(self):
                vehiculo = self.obtener_vehiculo()
                turbo = self.turbo.get()
                terreno = self.terreno.get()
                vehiculo.acelerar(turbo, terreno)
                self.mostrar_informacion()

    def detener(self):
        vehiculo = self.obtener_vehiculo()
        vehiculo.detener()
        self.mostrar_informacion()


if __name__ == "__main__":
    ventana = tk.Tk()
    aplicacion = InterfazVehiculos(ventana)
    ventana.mainloop()
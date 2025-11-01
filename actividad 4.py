# validación de datos - Registro de usuarios

import re

def validar_datos(nombre, edad, correo):
    print("Validando datos...\n")

    try:
        # --- Validar nombre ---
        if not isinstance(nombre, str):
            raise TypeError("El nombre debe ser texto.")
        if nombre.strip() == "":
            raise ValueError("El nombre no puede estar vacío.")
        if not all(c.isalpha() or c.isspace() for c in nombre):
            raise ValueError("El nombre solo puede contener letras y espacios.")

        # --- Validar edad ---
        if not edad.isdigit():
            raise TypeError("La edad debe ser un número entero.")
        edad = int(edad)
        if edad <= 0:
            raise ValueError("La edad debe ser mayor a cero.")
        if edad > 120:
            raise ValueError("La edad no puede ser mayor a 120.")

        # --- Validar correo ---
        patron_correo = r'^[\w\.-]+@[\w\.-]+\.\w+$'
        if not re.match(patron_correo, correo):
            raise ValueError("El correo no tiene un formato válido (ejemplo: usuario@dominio.com).")

        print("✅ Datos correctos!\n")
        return True

    except (TypeError, ValueError) as e:
        print(f"Error: {e}\n")
        return False

    finally:
        print("Registro finalizado.\n")


# --- Bucle para repetir hasta que todo esté bien ---
while True:
    nombre = input("Nombre? ")
    edad = input("Edad? ")
    correo = input("Correo? ")

    if validar_datos(nombre, edad, correo):
        print("Registro completado con éxito.")
        break  # Sale del bucle si todo es válido
    else:
        print("Por favor, intenta nuevamente.\n")
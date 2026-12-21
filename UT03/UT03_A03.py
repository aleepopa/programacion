"""UT03_A03. Formulario de registro de una aplicación.

Parte A. Escribe las funciones de un formulario de registro y un programa que las use para crear una cuenta:
• comprobar_usuario(nombre): lanza ValueError con un mensaje distinto si el nombre de usuario tiene
menos de 4 caracteres o si contiene algún espacio. Si es válido, no hace nada.
• leer_usuario(): pide el nombre de usuario hasta que es válido y lo devuelve. Llama a
comprobar_usuario() dentro de un bloque try y muestra el mensaje de la excepción.
• leer_edad(minima): pide la edad hasta que es un número entero no menor que minima, que por defecto
es 14, con un mensaje distinto si no se escribe un número o si la edad no llega a la mínima.
• El programa crea la cuenta con el usuario y la edad leídos. Cada función tiene un único return, al final, y los
bucles se controlan con su condición.
Parte B. Sin ejecutarlo, escribe la salida del programa siguiente y explica por qué la función mostrar() muestra
cada valor. Después, ejecútalo para comprobar tu predicción.

"""

#PARTE A

# función que comprueba si el nombre de usuario es válido
def comprobar_usuario(nombre: str) -> None:
    """Comprueba que el nombre de usuario sea válido."""

    # comprueba si el nombre tiene menos de 4 caracteres
    if len(nombre) < 4:
        raise ValueError("debe tener al menos 4 caracteres")
    # comprueba si el nombre contiene algún espacio
    if " " in nombre:
        raise ValueError("no puede contener espacios")

# función que pide un usuario hasta que sea válido
def leer_usuario() -> str:
    """Pide un nombre de usuario hasta que sea válido."""

    valido = False
    nombre = ""

    # repite mientras el nombre no sea válido
    while not valido:
        nombre = input("Usuario: ")

        # intenta comprobar si el usuario es válido
        try:
            comprobar_usuario(nombre)
            valido = True
        # si hay un error, muestra el mensaje correspondiente
        except ValueError as error:
            print("Usuario no válido:", error)

    # devuelve el nombre de usuario
    return nombre

# función que pide una edad igual o superior a la mínima
def leer_edad(minima: int = 14) -> int:
    """Pide una edad válida igual o superior a la mínima."""

    valido = False
    edad = 0

    # repite mientras la edad no sea válida
    while not valido:
        try:
            # pide la edad y la convierte en número entero
            edad = int(input("Edad: "))
            # comprueba si la edad es menor que la mínima
            if edad < minima:
                print(f"Debes tener al menos {minima} años.")
            else:
                valido = True
        # si no se escribe un número entero, muestra un mensaje
        except ValueError:
            print("La edad se escribe con cifras.")
    # devuelve la edad
    return edad

# lee el nombre de usuario
usuario = leer_usuario()
# lee la edad del usuario
edad = leer_edad()

# muestra el mensaje de cuenta creada
print(f"Cuenta creada: {usuario} ({edad} años)")

#PARTE B

"""Predicción con variables locales y globales."""
nivel = 1
def subir_nivel(nivel: int) -> int:
    """Devuelve el nivel siguiente."""
    nivel = nivel + 1
    print("Dentro:", nivel)
    return nivel
def mostrar() -> None:
    """Muestra el nivel global."""
    print("Global:", nivel)

subir_nivel(nivel)
mostrar()
nivel = subir_nivel(nivel)
mostrar()

# Dentro: 2
# Global: 1
# Dentro: 2
# Global: 2
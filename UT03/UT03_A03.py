"""Formulario de registro de una aplicación.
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
def comprobar_usuario(nombre: str) -> None:
    """Comprueba que el nombre de usuario sea válido."""
    if len(nombre) < 4:
        raise ValueError("debe tener al menos 4 caracteres")
    if " " in nombre:
        raise ValueError("no puede contener espacios")

def leer_usuario() -> str:
    """Pide un nombre de usuario hasta que sea válido."""
    valido = False
    nombre = ""
    while not valido:
        nombre = input("Usuario: ")
        try:
            comprobar_usuario(nombre)
            valido = True
        except ValueError as error:
            print("Usuario no válido:", error)
    return nombre

def leer_edad(minima: int = 14) -> int:
    """Pide una edad válida igual o superior a la mínima."""
    valido = False
    edad = 0
    while not valido:
        try:
            edad = int(input("Edad: "))
            if edad < minima:
                print(f"Debes tener al menos {minima} años.")
            else:
                valido = True
        except ValueError:
            print("La edad se escribe con cifras.")
    return edad

def main() -> None:
    """Crea una cuenta con el usuario y la edad introducidos."""
    usuario = leer_usuario()
    edad = leer_edad()
    print(f"Cuenta creada: {usuario} ({edad} años)")

if __name__ == "__main__":
    main()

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

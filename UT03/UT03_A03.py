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

# Función que comprueba si el nombre de usuario es válido
def comprobar_usuario(nombre: str) -> None:
    """Comprueba que el nombre de usuario sea válido."""

    # Comprueba si el nombre tiene menos de 4 caracteres
    if len(nombre) < 4:
        raise ValueError("debe tener al menos 4 caracteres")

    # Comprueba si el nombre contiene algún espacio
    if " " in nombre:
        raise ValueError("no puede contener espacios")

# Función que pide un usuario hasta que sea válido
def leer_usuario() -> str:
    """Pide un nombre de usuario hasta que sea válido."""

    valido = False
    nombre = ""

    # Repite mientras el nombre no sea válido
    while not valido:
        nombre = input("Usuario: ")

        # Intenta comprobar si el usuario es válido
        try:
            comprobar_usuario(nombre)
            valido = True

        # Si hay un error, muestra el mensaje correspondiente
        except ValueError as error:
            print("Usuario no válido:", error)

    # Devuelve el nombre de usuario
    return nombre

# Función que pide una edad igual o superior a la mínima
def leer_edad(minima: int = 14) -> int:
    """Pide una edad válida igual o superior a la mínima."""

    valido = False
    edad = 0

    # Repite mientras la edad no sea válida
    while not valido:
        try:
            # Pide la edad y la convierte en número entero
            edad = int(input("Edad: "))

            # Comprueba si la edad es menor que la mínima
            if edad < minima:
                print(f"Debes tener al menos {minima} años.")
            else:
                valido = True

        # Si no se escribe un número entero, muestra un mensaje
        except ValueError:
            print("La edad se escribe con cifras.")

    # Devuelve la edad
    return edad

# Función que crea la cuenta con el usuario y la edad
def main() -> None:
    """Crea una cuenta con el usuario y la edad introducidos."""

    # Lee el nombre de usuario
    usuario = leer_usuario()

    # Lee la edad del usuario
    edad = leer_edad()

    # Muestra el mensaje de cuenta creada
    print(f"Cuenta creada: {usuario} ({edad} años)")

# Ejecuta el programa principal
if __name__ == "__main__":
    main()

#PARTE B
"""Predicción con variables locales y globales."""

# Variable global que empieza valiendo 1
nivel = 1

# Función que aumenta el nivel en uno
def subir_nivel(nivel: int) -> int:
    """Devuelve el nivel siguiente."""

    # Suma uno al nivel recibido como parámetro
    nivel = nivel + 1

    # Muestra el nivel dentro de la función
    print("Dentro:", nivel)

    # Devuelve el nuevo nivel
    return nivel

# Función que muestra el nivel global
def mostrar() -> None:
    """Muestra el nivel global."""

    # Muestra el valor de la variable global
    print("Global:", nivel)

# Llama a la función con nivel = 1, pero no guarda el resultado
subir_nivel(nivel)

# Muestra el nivel global, que sigue siendo 1
mostrar()

# Llama a la función y guarda el resultado en nivel
nivel = subir_nivel(nivel)

# Muestra el nuevo valor de la variable global
mostrar()

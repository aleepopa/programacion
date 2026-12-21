"""Funciones de un videojuego.
Escribe un programa con las funciones siguientes, cada una con su cadena de documentación y sus anotaciones
de tipo:
• mostrar_cabecera(jugador): procedimiento que muestra el texto «Partida de» seguido del nombre del
jugador, entre dos líneas de asteriscos de la misma longitud que el texto.
• calcular_nivel(experiencia): devuelve el nivel del jugador. Se empieza en el nivel 1 y se sube uno por
cada 1000 puntos de experiencia, valor que se guarda en la constante PUNTOS_NIVEL: con 2500 puntos, el
nivel es 3.
• obtener_rango(nivel): devuelve «Novato» para los niveles 1 a 4, «Veterano» para los niveles 5 a 9 y
«Leyenda» a partir del nivel 10.
• El programa lee el nombre del jugador y su experiencia, llama a las tres funciones y muestra el nivel y el rango.
Solo el programa lee datos; calcular_nivel() y obtener_rango() devuelven su resultado sin mostrar
nada.
"""

NIVEL_1 = 1000

def mostrar_cabecera(jugador: str) -> None:
    """Muestra la cabecera de la partida del jugador."""
    texto = f"Partida de {jugador}"
    print("*" * len(texto))
    print(texto)
    print("*" * len(texto))

def calcular_nivel(experiencia: int) -> int:
    """Calcula el nivel del jugador según su experiencia."""
    nivel = experiencia // NIVEL_1 + 1
    return nivel

def obtener_rango(nivel: int) -> str:
    """Devuelve el rango correspondiente al nivel."""
    if nivel <= 4:
        rango = "Novato"
    elif nivel <= 9:
        rango = "Veterano"
    else:
        rango = "Leyenda"
    return rango

def main() -> None:
    """Lee los datos del jugador y muestra su nivel y rango."""
    jugador = input("Jugador: ")
    experiencia = int(input("Experiencia: "))

    mostrar_cabecera(jugador)

    nivel = calcular_nivel(experiencia)
    rango = obtener_rango(nivel)

    print("Nivel:", nivel)
    print("Rango:", rango)

if __name__ == "__main__":
    main()

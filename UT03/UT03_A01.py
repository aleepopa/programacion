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

#constante que indica cuantos puntos de xp necesita el 
#usuario para subir de nivel
NIVEL_1 = 1000

def mostrar_cabecera(jugador: str) -> None:
    """Muestra la cabecera de la partida del jugador."""
    texto = f"Partida de {jugador}" # texto que queremos mostrar
    print("*" * len(texto)) #calcula long de texto y muestra * segun caracteres tiene
    print(texto) #muestra nombre de jugador
    print("*" * len(texto)) # vuelve a mostrar asteriscos debajo

def calcular_nivel(experiencia: int) -> int:
    """Calcula el nivel del jugador según su experiencia."""
    nivel = experiencia // NIVEL_1 + 1 # divide la xp entre los puntos para subir el nivel, suma 1 porque el jugador ya empieza en el nivel 1
    return nivel #devuelve el nivel calculado

def obtener_rango(nivel: int) -> str:
    """Devuelve el rango correspondiente al nivel."""
    if nivel <= 4:
        rango = "Novato"
    elif nivel <= 9:
        rango = "Veterano"
    else:
        rango = "Leyenda"
    return rango #devuelve el rango obtenido

def main() -> None:
    """Lee los datos del jugador y muestra su nivel y rango."""
    jugador = input("Jugador: ") #se le pide el nombre al jugador
    experiencia = int(input("Experiencia: ")) #se pide la xp y la convierte a entero

    mostrar_cabecera(jugador) #se llama a la funcion que muestra la cabecera
    nivel = calcular_nivel(experiencia) #calcula el nivel del juagdor
    rango = obtener_rango(nivel) #calcula el rango segun el nivel

    print("Nivel:", nivel)
    print("Rango:", rango)

#Esta condición hace que main() se ejecute caudno se iinicia este archivo
if __name__ == "__main__":  
    main()

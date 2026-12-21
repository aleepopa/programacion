""" UT03_A02 Calcula el precio de varias entradas para un festival.

Escribe la función precio_entradas(), que calcula el importe de varias entradas de un festival, y úsala para
mostrar el importe de cuatro compras:
• Parámetros: el número de entradas; el precio de cada entrada, que por defecto es 45 €; los gastos de gestión
por entrada, que por defecto son 2,50 €, y si se paga con el carné joven, que por defecto es False.
• Cada entrada cuesta su precio más los gastos de gestión. Con el carné joven, el precio, pero no los gastos de
gestión, tiene un descuento del 20 %, que se guarda en una constante.
• Escribe también la función formato_euros(), que devuelve un importe con dos decimales, coma decimal y
el símbolo €.
• Calcula estas compras, una llamada por compra: 2 entradas generales; 3 entradas con carné joven; 1 abono
VIP de 120 €, y 4 entradas de 30 € compradas en la taquilla, que no cobra gastos de gestión, con carné joven.
• Usa argumentos con nombre cuando el valor no se entienda por sí solo y pasa por posición solo el número de
entradas.
"""

# Constante que indica el descuento del carné joven (20 %)
DESCUENTO_JOVEN = 0.20

# funcion que calcula el precio total de las entradas
def precio_entradas(cantidad_entradas: int, precio: float = 45.0,
                    gastos_gestion: float = 2.50, carne_joven: bool = False) -> float:
    """Calcula el importe de varias entradas."""

    #si tiene carnet joven, se hace el descuento
    if carne_joven:
        precio = precio * (1 - DESCUENTO_JOVEN)

    #calcula el precio total de las entradas incluyendo los gastos de gestion
    total = cantidad_entradas * (precio + gastos_gestion)

    #devuelve el importe total
    return total

#funcion para que el resultado esté en formato europeo
def formato_euros(importe: float) -> str:
    """Devuelve un importe con dos decimales, coma decimal y €."""
    resultado = f"{importe:.2f}".replace(".", ",") + " €"
    return resultado

# muestra el precio de 2 entradas generales
print("2 entradas generales:", formato_euros(precio_entradas(2)))
# muestra el precio de tres entradas con carné joven
print("3 entradas con carné joven:", formato_euros(precio_entradas(3, carne_joven=True)))
# muestra el precio de 1 abono vip
print("1 abono VIP:", formato_euros(precio_entradas(1, precio=120)))
# muestra el precio de 4 entradas de 30 euros sin gastos de gestión y con carnet joven
print("4 entradas en taquilla con carné joven:", formato_euros(precio_entradas(4, precio=30, gastos_gestion=0, carne_joven=True)))
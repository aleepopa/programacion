"""Calcula el precio de varias entradas para un festival.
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

DESCUENTO_JOVEN = 0.20

def precio_entradas(numero: int, precio: float = 45.0, gastos: float = 2.50,
                    carne_joven: bool = False) -> float:
    """Calcula el importe total de una compra de entradas."""

    if carne_joven:
        precio = precio * (1 - DESCUENTO_JOVEN)
    total = numero * (precio + gastos)
    return total

def formato_euros(importe: float) -> str:
    """Devuelve un importe con dos decimales y formato europeo."""
    resultado = f"{importe:.2f}".replace(".", ",") + " €"
    return resultado

def main() -> None:
    """Calcula y muestra cuatro compras de entradas."""
    compra1 = precio_entradas(2)
    compra2 = precio_entradas(3, carne_joven=True)
    compra3 = precio_entradas(1, precio=120)
    compra4 = precio_entradas(4, precio=30, gastos=0, carne_joven=True)

    print("2 entradas generales:", formato_euros(compra1))
    print("3 entradas con carné joven:", formato_euros(compra2))
    print("1 abono VIP:", formato_euros(compra3))
    print("4 entradas en taquilla con carné joven:", formato_euros(compra4))

if __name__ == "__main__":
    main()

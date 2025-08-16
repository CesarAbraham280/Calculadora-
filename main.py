
from typing import Iterable, Union

Num = Union[int, float]


def addmultiplenumbers(lista: Iterable[Num]) -> Num:
    """
    Se suman todos los números de una lista.
    - Lista vacía = 0
    - Acepta numeros int y float (positivos y negativos)
    """
    total = 0
    for x in lista:
        total += x
    return total


def multiplymultiplenumbers(lista: Iterable[Num]) -> Num:
    """
    Se multiplica todos los números de una lista.
    - Lista vacía -> 1 (identidad de la multiplicación)
    - Acepta int y float (positivos y negativos)
    """
    producto: Num = 1
    for x in lista:
        producto *= x
    return producto


def isitaninteger(numero: Num) -> bool:
    """
    True si el número es entero (7 o 7.0), False si no.
    Nota: Excluye bool (True/False) para evitar contarlos como 1/0.
    """
    if isinstance(numero, bool):
        return False
    try:
        return float(numero).is_integer()
    except (TypeError, ValueError):
        return False


def isiteven(numero: Num) -> bool:
    """
    True si el número es par Y entero, de lo contrario False.
    """
    if not isitaninteger(numero):
        return False
    n = int(numero)
    return n % 2 == 0


def _parse_lista_numeros(entrada: str) -> list[Num]:
    """
    Convierte '1, 2.5, -3' -> [1.0, 2.5, -3.0]
    Vacío o espacios -> []
    """
    if not entrada.strip():
        return []
    partes = [p.strip() for p in entrada.split(",")]
    return [float(p) for p in partes if p != ""]




def main() -> None:
  
  print(" Menu  de una calculadora mas pro en consola")
  print("Opciones:")
  print("  1) Sumar varios números")
  print("  2) Multiplicar varios números")
  print("  3) ¿Es par (y entero)?")
  print("  4) ¿Es un entero?")
  print("  5) Salir")

  while True:
        opcion = input("\nFavor de eligir una opción del 1 al 5): ").strip()

        if opcion == "1":
            entrada = input("Escribe números cualquiera separados por comas (P/E. 1, 2.5, -3): ")
            numeros = _parse_lista_numeros(entrada)
            resultado = addmultiplenumbers(numeros)
            print(f"Su resultado es el siguiente: {resultado}")

        elif opcion == "2":
            entrada = input("Escribe números cualquiera separados por comas (P/E. 4, -5, 6.7): ")
            numeros = _parse_lista_numeros(entrada)
            resultado = multiplymultiplenumbers(numeros)
            print(f"Su resultado es el siguiente: {resultado}")

        elif opcion == "3":
            entrada = input("Escribe cualquier número (P/E. 6, 7.0, -3.8): ").strip()
            try:
                numero = float(entrada)
                print(f"¿Es par y entero?: {isiteven(numero)}")
            except ValueError:
                print("Entrada no válida. Escribe un número.")

        elif opcion == "4":
            entrada = input("Escribe cuaquier  número (ej. 3, 7.0, 7.3): ").strip()
            try:
                numero = float(entrada)
                print(f"¿Es un entero?: {isitaninteger(numero)}")
            except ValueError:
                print("Entrada no válida. Escribe un número.")

        elif opcion == "5":
            print("¡Hasta luego  Adios que tenga un buendia!")
            break
        
        else:
            print("Opción no válida. Elige 1-5.")



if __name__=="__main__":
  main()
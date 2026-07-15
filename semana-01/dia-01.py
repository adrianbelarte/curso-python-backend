"""
Semana 1 - Día 1: Tipado estático en Python
Temas: typing básico, Optional/Union, genéricos, TypeVar, Protocol
"""

from typing import Union, TypeVar, Protocol


# ---------------------------------------------------------------------------
# Ejercicio 1: tipado completo de una función
# ---------------------------------------------------------------------------
def calcular_media(numeros: list[int | float]) -> float | None:
    if not numeros:
        return None
    return sum(numeros) / len(numeros)


# ---------------------------------------------------------------------------
# Ejercicio 2: obtener_config
# El parámetro `clave` es un str (el nombre de la clave a buscar).
# El retorno es int | str | None, según lo que exista en la configuración.
# ---------------------------------------------------------------------------
config: dict[str, int | str] = {
    "timeout": 30,
    "modo": "produccion",
}


def obtener_config(clave: str) -> Union[int, str, None]:
    return config.get(clave)


# ---------------------------------------------------------------------------
# Ejercicio 3: función genérica que devuelve el último elemento
# ---------------------------------------------------------------------------
T = TypeVar("T")


def ultimo(elementos: list[T]) -> T:
    return elementos[-1]


# ---------------------------------------------------------------------------
# Ejercicio 4: Protocol Comparable
# El cuerpo de un método en un Protocol es solo la firma (usa "...", nunca
# una implementación real ni "return bool").
# ---------------------------------------------------------------------------
class Comparable(Protocol):
    def es_mayor_que(self, otro: "Comparable") -> bool:
        ...


def el_mayor(a: Comparable, b: Comparable) -> Comparable:
    if a.es_mayor_que(b):
        return a
    return b


class Dinero:
    """Ejemplo de clase que cumple el Protocol sin heredar de él."""

    def __init__(self, cantidad: float):
        self.cantidad = cantidad

    def es_mayor_que(self, otro: "Dinero") -> bool:
        return self.cantidad > otro.cantidad


if __name__ == "__main__":
    print(calcular_media([1, 2, 3]))          # 2.0
    print(calcular_media([]))                 # None

    print(obtener_config("timeout"))          # 30
    print(obtener_config("modo"))             # produccion
    print(obtener_config("no_existe"))        # None

    print(ultimo([1, 2, 3]))                  # 3
    print(ultimo(["a", "b"]))                 # b

    ganador = el_mayor(Dinero(100), Dinero(50))
    print(ganador.cantidad)                   # 100
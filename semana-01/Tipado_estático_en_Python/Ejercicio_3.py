#Ejercicio 3 (Generics):
#Escribe una función genérica ultimo(elementos: list[T]) -> T 
# que devuelva el último elemento de una lista, manteniendo el tipo genérico. 
# Pruébala mentalmente con una lista de int y una de str.

from typing import TypeVar

T = TypeVar("T")

def ultimo(elementos: list[T]) -> T:
    return elementos[-1]

print(ultimo([1,2,3]))
print(ultimo(["a", "b"]))
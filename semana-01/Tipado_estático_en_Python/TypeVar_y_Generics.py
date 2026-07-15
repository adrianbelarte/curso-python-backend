from typing import TypeVar

T = TypeVar("T")

def primero(elementos: list[T]) -> T:
    return elementos[0]

print(primero([1,2,3]))
print(primero(["a", "b"]))
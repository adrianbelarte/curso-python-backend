#Ejercicio 4 (Protocol — el más importante):
#Crea un Protocol llamado Comparable que exija un método es_mayor_que(self, otro) -> bool. 
# Luego escribe una función el_mayor(a: Comparable, b: Comparable) -> 
# Comparable que devuelva el mayor de los dos usando ese método.

from typing import Protocol

class Comparable(Protocol):
    def es_mayor_que(self, otro) -> bool:
        ...

def el_mayor(a: Comparable, b: Comparable):
    if a.es_mayor_que(b):
        return a
    return b

class Dinero:
    def __init__(self, cantidad: float):
        self.cantidad = cantidad
    def es_mayor_que(self, otro: "Dinero") -> bool:
        return self.cantidad > otro.cantidad

el_mayor(Dinero(100), Dinero(50))
from typing import Protocol, Dict
from dataclasses import dataclass

@dataclass
class Producto:
    nombre: str
    precio: float

class TienePrecio(Protocol):
    precio: float

def aplicar_descuento(item: TienePrecio, porcentaje: float) -> float:
    return item.precio * (1 - porcentaje / 100)

def obtener_producto( id :int) -> Producto:
    return productos[id]

productos: Dict[int, Producto] = {
    1: Producto(nombre="Teclado", precio=25.99),
    2: Producto(nombre="Ratón", precio=15.50),
    3: Producto(nombre="Monitor", precio=120.00),
}

producto = obtener_producto(2)
precio_final = aplicar_descuento(producto, 20)
print(f"Nombre: {producto.nombre}, Precio original: {producto.precio}, Precio con descuento: {precio_final:.2f}")
from typing import List, Dict, Tuple

def nombres_usuarios(usuarios: List[Dict[str,str]]) -> List[str]:
    return [u["nombre"] for u in usuarios]

lista_usuarios: List[Dict[str, str]] = [
    {"nombre": "Adrian"},
    {"nombre": "Pedro"},
    {"nombre": "Haydee"}
]

print(nombres_usuarios(lista_usuarios))
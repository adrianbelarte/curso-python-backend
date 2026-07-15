#Escribe una función obtener_config(clave) que reciba un str y devuelva o bien un int, 
# o un str, o None si la clave no existe. Tipa correctamente el retorno con Union (o |).
from typing import Union

config: dict[str, int | str] = {
    "timeout": 30,
    "modo": "produccion",
}

def obtener_config(clave: str) -> Union[int, str, None]:
    return config.get(clave)  # .get() devuelve None si la clave no existe
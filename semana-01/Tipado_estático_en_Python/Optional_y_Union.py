from typing import Optional, Union

def buscar_usuario(id: int) -> Optional[str]:
    if id == 1:
        return "Adrian"
    return None

def procesar(valor: Union[int, str]) -> str:
    return str(valor)

def buscar_user(id: int) -> str | None:
    ...

id_1: int = 1
id_2: int = 2
str_1: str = "adri"

print(buscar_usuario(id_1))
print(buscar_usuario(id_2))
print(procesar(id_1))
print(buscar_user(id_1))
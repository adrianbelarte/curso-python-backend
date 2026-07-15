# Añade tipado completo a esta función (parámetros y retorno):

def calcular_media(numeros: list[int | float]) -> float | None:
    if not numeros:
        return None
    return sum(numeros) / len(numeros)
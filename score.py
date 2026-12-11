from entrada_datos import *
from reglas import *

def rango_score(usuario):
    """Limita el score para que se encuntre dentro del rango de 0 a 10.

    Args:
        score: puntuaje obtenido por el usuario en base a las reglas.

    Returns:
        retorna: Un score ajustado dentro del rango permitido.
    """
    score = usuario["resultados"]["score"]
    if score > 10:
        score = 10

    elif score < 0:
        score = 0

    usuario["resultados"]["score"] = score

def contar_perfiles(usuarios, perfil):
    cantidad_perfil = 0
    for usuario in usuarios:
        if usuario["resultados"]["perfil"] == perfil:
            cantidad_perfil += 1

    return cantidad_perfil



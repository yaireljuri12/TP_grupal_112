import json

def cargar_reglas_json(path):
    """Carga y devuelve el diccionario con todas las reglas desde reglas.json."""
    with open(path, "r", encoding="utf-8") as archivo:
        datos = json.load(archivo)
    return datos

def guardar_recomendacion(usuario, pelicula):
    usuario["resultados"]["recomendaciones"].append(pelicula)

def comparar_criterios(usuario, regla, campo_usuario_1, campo_usuario_2=None):

    if campo_usuario_2 == None:
        igualdad = usuario[campo_usuario_1] == regla[0]
        pelicula = regla[1]

    else:
        igualdad = usuario[campo_usuario_1] == regla[0] and usuario[campo_usuario_2] == regla[1]
        pelicula = regla[2]

    return igualdad, pelicula

def evaluar_reglas(usuario, lista_reglas, funcion_comparadora, campo_usuario_1, campo_usuario_2 = None):
    for regla in lista_reglas:
        igualdad, pelicula = funcion_comparadora(usuario, regla, campo_usuario_1, campo_usuario_2)

        if igualdad:
            guardar_recomendacion(usuario, pelicula)

# REGLA 1
def genero_popularidad(usuario, regla_recomendacion):
    for regla in regla_recomendacion:
        if regla["genero"] == usuario["genero"]:
            evaluar_reglas(usuario, regla["recomendaciones"], comparar_criterios, "popularidad")

# REGLA 2
def genero_tipo(usuario, regla_recomendacion):
    for regla in regla_recomendacion:
        if regla["genero"] == usuario["genero"]:
            evaluar_reglas(usuario, regla["recomendaciones"], comparar_criterios, "tipo")


# REGLA 3
def genero_epoca(usuario, regla_recomendacion):
    for regla in regla_recomendacion:
        if regla["genero"] == usuario["genero"]:
            evaluar_reglas(usuario, regla["recomendaciones"], comparar_criterios, "epoca")

# REGLA 4
def genero_calificacion(usuario, regla_recomendacion):
    for regla in regla_recomendacion:
        if usuario["calificacion"] >= regla["calificacion_minima"]:
            evaluar_reglas(usuario, regla["recomendaciones"], comparar_criterios, "genero")

# REGLA 5
def duracion_calificacion(usuario, regla_recomendacion):
    for regla in regla_recomendacion:
        if usuario["calificacion"] >= regla["calificacion_minima"]:
            for minimo, maximo, pelicula in regla["recomendaciones"]:
                if maximo == "infinito":
                    maximo = float("inf")
                if minimo < usuario["duracion"] <= maximo:
                    guardar_recomendacion(usuario, pelicula)

# REGLA 6
def genero_idioma_tono(usuario, regla_recomendacion):
    for regla in regla_recomendacion:
        if usuario["genero"] == regla["genero"]:
            evaluar_reglas(usuario, regla["recomendaciones"], comparar_criterios, "idioma", "tono")

# REGLA 7
def edad_genero_tipo(usuario, regla_recomendacion):
    for regla in regla_recomendacion:
        if usuario["edad"] >= regla["edad_minima"]:
            evaluar_reglas(usuario, regla["recomendaciones"], comparar_criterios, "genero", "tipo")

# REGLA 8
def genero_epoca_tipo_popularidad(usuario, regla_recomendacion):
    for regla in regla_recomendacion:
        if usuario["genero"] == regla["genero"]:
            for epoca in regla["epocas"]:
                if epoca == usuario["epoca"]:
                    evaluar_reglas(usuario, regla["epocas"][epoca], comparar_criterios, "tipo", "popularidad")

# REGLA 9
def edad_idioma_tono(usuario, regla_score_idioma_tono):
    """Aplica las reglas de idioma y tono según la edad del usuario."""
    for regla in regla_score_idioma_tono:
        if usuario["edad"] >= regla["edad_minima"]:
            for idioma, tono, puntos in regla["reglas"]:
                if (idioma is None or idioma == usuario["idioma"]) and (
                    tono is None or tono == usuario["tono"] 
                ):
                    usuario["resultados"]["score"] += puntos
            break

# REGLA 10
def edad_epoca_tipo(usuario, regla_score_epoca_tipo):
    for regla in regla_score_epoca_tipo:
        if usuario["edad"] >= regla["edad_minima"]:
            for epoca, tipo, puntos in regla["reglas"]:
                if (epoca == None or epoca == usuario["epoca"]) and (tipo == None or tipo == usuario["tipo"]):
                    usuario["resultados"]["score"] += puntos
            break

# REGLA 11               
def duracion_edad(usuario, tabla_reglas):
    categoria_duracion = buscar_categoria_maxima(usuario["duracion"], tabla_reglas["rango_duracion"], "duracion_maxima", "tipo_duracion")

    for bloque in tabla_reglas["tabla_reglas_score_duracion_edad"]:
        if usuario["edad"] >= bloque["edad_minima"]:
            for duracion_regla, puntos in bloque["reglas"]:
                if duracion_regla == None or duracion_regla == categoria_duracion:
                    usuario["resultados"]["score"] += puntos
            break

def determinar_perfil(usuario):
    """Determina el perfil del usuario según su edad."""
    score = usuario["resultados"]["score"]
    if score <= 4:
        perfil = "adulto"
    elif score <= 8:
        perfil = "adolescente"
    else:
        perfil = "infantil"

    return perfil
    
def buscar_categoria_maxima(valor, reglas, clave_maxima, clave_categoria):
    """Busca la categoría cuyo valor máximo incluye el dato."""
    for regla in reglas:
        if regla[clave_maxima] == "infinito":
            regla[clave_maxima] = float("inf")
        if valor <= regla[clave_maxima]:
            return regla[clave_categoria]
    return None

def aplicar_reglas_recomendacion(usuario, reglas):
    """Ejecuta las 8 reglas de recomendación y guarda las coincidencias en el usuario."""
    usuario["resultados"]["recomendaciones"] = []

    genero_popularidad(usuario, reglas["regla_recomendacion_1"])
    genero_tipo(usuario, reglas["regla_recomendacion_2"])
    genero_epoca(usuario, reglas["regla_recomendacion_3"])
    genero_calificacion(usuario, reglas["regla_recomendacion_4"])
    duracion_calificacion(usuario, reglas["regla_recomendacion_5"])
    genero_idioma_tono(usuario, reglas["regla_recomendacion_6"])
    edad_genero_tipo(usuario, reglas["regla_recomendacion_7"])
    genero_epoca_tipo_popularidad(usuario, reglas["regla_recomendacion_8"])

    return usuario["resultados"]["recomendaciones"]




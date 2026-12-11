import re
from score import *

def guardar_datos_csv(lista_usuarios, path):
    with open(path, "w", encoding="utf-8") as archivo:
        archivo.write("nombre, edad, genero, score, perfil\n")
        for usuario in lista_usuarios:
            linea = f"{usuario['nombre']},{usuario['edad']},{usuario['genero']},{usuario['resultados']['score']},{usuario['resultados']['perfil']}\n"
            archivo.write(linea)

def cargar_usuarios_csv(path):
    datos_usuario = []
    with open(path, "r", encoding="utf-8") as archivo:
        cabecera = archivo.readline()
        for linea in archivo:
            registro = re.split(",|\n", linea)
            dato = {
                "nombre": registro[0],
                "edad": int(registro[1]),
                "genero": registro[2],
                "resultados": {
                    "score": int(registro[3]),
                    "perfil": registro[4]
                }
            }
            datos_usuario.append(dato)
        return datos_usuario

def mostrar_datos_csv(dato):
    print(f"\n--- Datos de {dato['nombre']} ---")
    print("Nombre:", dato["nombre"])
    print("Edad:", dato["edad"])
    print("Género:", dato["genero"])
    print("Score:", dato["resultados"]["score"])
    print("Perfil:", dato["resultados"]["perfil"])

def contar_genero(lista_usuarios, genero):
    cantidad = 0
    for usuario in lista_usuarios:
        if usuario["genero"] == genero:
            cantidad += 1
    return cantidad

def actualizar_total_score(lista_usuarios):
    total_score = 0
    for usuario in lista_usuarios:
        total_score += usuario["resultados"]["score"]
    return total_score

def maximo_score(lista_usuarios):
    if not lista_usuarios:
        return None
    score_maximo = lista_usuarios[0]["resultados"]["score"]
    for usuario in lista_usuarios:
        score = usuario["resultados"]["score"]
        if score > score_maximo:
            score_maximo = score
    return score_maximo

def minimo_score(lista_usuarios):
    if not lista_usuarios:
        return None
    score_minimo = lista_usuarios[0]["resultados"]["score"]
    for usuario in lista_usuarios:
        score = usuario["resultados"]["score"]
        if score < score_minimo:
            score_minimo = score
    return score_minimo

def usuario_mayor_duracion(lista_usuarios):
    if not lista_usuarios:
        return None

    usuario_mayor = lista_usuarios[0]

    for usuario in lista_usuarios:
        if usuario["duracion"] > usuario_mayor["duracion"]:
            usuario_mayor = usuario

    return f"{usuario_mayor['nombre']} ({usuario_mayor['duracion']} min)"


def usuario_menor_duracion(lista_usuarios):
    if not lista_usuarios:
        return None

    usuario_menor = lista_usuarios[0]

    for usuario in lista_usuarios:
        if usuario["duracion"] < usuario_menor["duracion"]:
            usuario_menor = usuario

    return f"{usuario_menor['nombre']} ({usuario_menor['duracion']} min)"


def calcular_promedio(total_score, usuarios):
    promedio = 0
    if len(usuarios) > 0:
        promedio = total_score / len(usuarios)
        
    return promedio


def calcular_porcentaje_perfiles(cantidad_perfil, usuarios):
    porcentaje = 0
    if len(usuarios) > 0:
        porcentaje = cantidad_perfil * 100 / len(usuarios)
    
    return porcentaje

def contar_categoria(lista_usuarios, ruta, valor_buscado):
    """Cuenta usuarios que coinciden con una ruta de datos y un valor."""
    cantidad = 0
    for usuario in lista_usuarios:
        valor_usuario = usuario
        for campo in ruta:
            valor_usuario = valor_usuario[campo]
        if valor_usuario == valor_buscado:
            cantidad += 1
    return cantidad

def calcular_estadisticas(lista_usuarios):
    if not lista_usuarios:
        return None
    else:
        estadisticas_resultados = {}

        estadisticas_resultados["Cantidad de terror"] = contar_genero(lista_usuarios, "terror")
        estadisticas_resultados["Cantidad de comedia"] = contar_genero(lista_usuarios, "comedia")
        estadisticas_resultados["Cantidad de drama"] = contar_genero(lista_usuarios, "drama")
        estadisticas_resultados["Score total"] = actualizar_total_score(lista_usuarios)
        estadisticas_resultados["Score maximo"] = maximo_score(lista_usuarios)
        estadisticas_resultados["Score minimo"] = minimo_score(lista_usuarios)
        estadisticas_resultados["Porcentaje de perfiles adultos"] = calcular_porcentaje_perfiles(contar_perfiles(lista_usuarios, "adulto"), lista_usuarios)
        estadisticas_resultados["Porcentaje de perfiles adolescentes"] = calcular_porcentaje_perfiles(contar_perfiles(lista_usuarios, "adolescente"), lista_usuarios)
        estadisticas_resultados["Porcentaje de perfiles infantiles"] = calcular_porcentaje_perfiles(contar_perfiles(lista_usuarios, "infantil"), lista_usuarios)
        estadisticas_resultados["Mayor duracion"] = usuario_mayor_duracion(lista_usuarios)
        estadisticas_resultados["Menor duracion"] = usuario_menor_duracion(lista_usuarios)
        estadisticas_resultados["Promedio de score"] = calcular_promedio(actualizar_total_score(lista_usuarios), lista_usuarios)
        
        return estadisticas_resultados

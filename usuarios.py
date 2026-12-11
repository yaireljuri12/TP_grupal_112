from estadisticas import *
from colorama import Fore

def cargar_usuarios_json(path):
    with open(path, "r", encoding="utf-8") as archivo:
        datos = json.load(archivo)
    return datos

def guardar_usuarios_json(lista_usuarios, path):
    with open(path, "w", encoding="utf-8") as archivo:
        json.dump(lista_usuarios, archivo, indent=4)

def crear_usuario():
    datos_usuario = {}
    datos_usuario["nombre"] = nombre_usuario()
    datos_usuario["edad"] = validar_edad()
    datos_usuario["genero"] = genero_pelicula()
    datos_usuario["epoca"] = epoca_pelicula()
    datos_usuario["idioma"] = idioma_pelicula()
    datos_usuario["duracion"] = duracion_pelicula()
    datos_usuario["tipo"] = tipo_pelicula()
    datos_usuario["popularidad"] = popularidad_pelicula()
    datos_usuario["tono"] = tono_pelicula()
    datos_usuario["calificacion"] = calificacion_pelicula()

    datos_usuario["resultados"] = {
        "recomendaciones": [],
        "score": 5,
        "perfil": None
    }

    return datos_usuario

def mostrar_recomendaciones_usuario(usuario):
    """Muestra en pantalla las recomendaciones obtenidas para un usuario a partir de su diccionario.

    Args:
        usuario (dict): Diccionario con toda la información y preferencias del usuario.
    """
    print(Fore.LIGHTCYAN_EX + f"\n--- Recomendaciones para el usuario {usuario['nombre']} ---")
    print(Fore.LIGHTBLUE_EX + "Recomendaciones:")
    
    for recomendacion in usuario["resultados"]["recomendaciones"]:
        print(Fore.LIGHTGREEN_EX + "- " + recomendacion)


def mostrar_perfiles(lista_usuarios):
    """Lista usuarios agrupados por perfil de edad(adulto, adolescente, infantil) y muestra sus nombres en pantalla."""
    if not lista_usuarios:
        print("Todavía no hay perfiles para mostrar. ❌")
        return

    print("\n--- Perfiles de usuarios ---")
    for perfil in ("adulto", "adolescente", "infantil"):
        if perfil == "adulto":
            nombre_perfil = "Adulto"
        elif perfil == "adolescente":
            nombre_perfil = "Adolescente"
        else:
            nombre_perfil = "Infantil"
        nombres = []
        for usuario in lista_usuarios:
            if usuario["resultados"]["perfil"] == perfil:
                nombres.append(usuario["nombre"])
        if nombres:
            listado = nombres[0]
            for indice in range(1, len(nombres)):
                listado = listado + ", " + nombres[indice]
        else:
            listado = "Sin usuarios"
        print(f"{nombre_perfil}: {listado}")

def procesar_usuario(usuario, reglas):
    """Asigna el perfil, genera recomendaciones y calcula el score."""
    aplicar_reglas_recomendacion(usuario, reglas)
    edad_idioma_tono(usuario, reglas["tabla_reglas_score_idioma_tono"])
    edad_epoca_tipo(usuario, reglas["tabla_reglas_score_epoca_tipo"])
    duracion_edad(usuario, reglas)
    rango_score(usuario)

    usuario["resultados"]["perfil"] = determinar_perfil(usuario)
    
def mostrar_usuarios(lista_usuarios):
    """Muestra los usuarios cargados y su perfil."""
    if not lista_usuarios:
        print("Todavía no hay usuarios cargados. ❌")
        return

    print("\n--- Usuarios cargados ---")

    numero = 1
    for usuario in lista_usuarios:
        nombre = usuario["nombre"]
        perfil = usuario["resultados"]["perfil"]

        print(f"{numero}. {nombre} ({perfil})")
        numero += 1

def seleccionar_usuario(lista_usuarios):
    if not lista_usuarios:
        print("Todavía no hay usuarios cargados. Elegí primero 'Cargar usuario'. ❌")
        return None

    print("\nUsuarios:")
    numero = 1

    for usuario in lista_usuarios:
        print(f"{numero}. {usuario['nombre']}")
        numero += 1

    while True:
        opcion = input("Seleccioná el número de usuario: ")

        numero = 1
        for usuario in lista_usuarios:
            if opcion == str(numero):
                return usuario
            numero += 1

        print(f"Número inválido. Elegí entre 1 y {len(lista_usuarios)}. ❌")


def mostrar_datos_usuario(usuario):
    """Muestra en pantalla los datos ingresados por el usuario.

    Args:
        usuario (dict): Diccionario con toda la información y preferencias del usuario.
    """
    print(Fore.LIGHTCYAN_EX + f"\n--- Datos del usuario {usuario['nombre']} ---")
    print(Fore.MAGENTA + "Nombre:", usuario["nombre"])
    print(Fore.YELLOW + "Edad:", usuario["edad"])
    print(Fore.LIGHTBLUE_EX + "Género de la pelicula:", usuario["genero"])
    print(Fore.LIGHTGREEN_EX + "Época de la pelicula:", usuario["epoca"])
    print(Fore.LIGHTBLACK_EX + "Idioma de la pelicula:", usuario["idioma"])
    print(Fore.LIGHTCYAN_EX + "Duración máxima:", usuario["duracion"], "minutos")
    print(Fore.LIGHTRED_EX + "Tipo de película:", usuario["tipo"])
    print(Fore.LIGHTYELLOW_EX + "Popularidad de la película:", usuario["popularidad"])
    print(Fore.LIGHTWHITE_EX + "Tono de la película:", usuario["tono"])
    print(Fore.CYAN + "Calificación mínima de la pelicula:", usuario["calificacion"])
    print(Fore.RED + "Score:", usuario["resultados"]["score"])
    print(Fore.YELLOW + "Perfil:", usuario["resultados"]["perfil"])

def mostrar_recomendaciones_usuario(usuario):
    """Muestra en pantalla las recomendaciones obtenidas para un usuario a partir de su diccionario.

    Args:
        usuario (dict): Diccionario con toda la información y preferencias del usuario.
    """
    print(Fore.LIGHTCYAN_EX + f"\n--- Recomendaciones para el usuario {usuario['nombre']} ---")
    print(Fore.LIGHTBLUE_EX + "Recomendaciones:")
    
    for recomendacion in usuario["resultados"]["recomendaciones"]:
        print(Fore.LIGHTGREEN_EX + "- " + recomendacion)


def salidas_estadisticas(lista_estadisticas):
    """Muestra en pantalla las estadísticas obtenidas de las consultas realizadas.


    Args:
        cantidad_terror: Cantidad de usuarios que prefieren terror.
        cantidad_comedia: Cantidad de usuarios que prefieren comedia.
        cantidad_drama: Cantidad de usuarios que prefieren drama.
        porcentaje_adultos: Porcentaje de perfiles adultos.
        porcentaje_adolescentes: Porcentaje de perfiles adolescentes.
        porcentaje_infantil: Porcentaje de perfiles infantiles.
        promedio_score: Promedio de los scores obtenidos.
        score_maximo: Mayor score obtenido.
        score_minimo: Menor score obtenido.
        mayor_duracion: Mayor duración de película registrada.
        menor_duracion: Menor duración de película registrada.

    Returns:
        retorna: None, la función muestra las estadísticas en pantalla.
    """
    if not lista_estadisticas:
        print(Fore.YELLOW + "\nNo hay usuarios cargados para mostrar estadísticas. ❌")
    else:
        print(Fore.LIGHTCYAN_EX + "\n--- Estadísticas de las consultas realizadas ---")
        print(Fore.CYAN + f"Usuarios que prefieren terror: {lista_estadisticas["Cantidad de terror"]}")
        print(Fore.MAGENTA + f"Usuarios que prefieren comedia: {lista_estadisticas["Cantidad de comedia"]}")
        print(Fore.YELLOW + f"Usuarios que prefieren drama: {lista_estadisticas["Cantidad de drama"]}")
        print(Fore.LIGHTCYAN_EX + f"Score maximo: {lista_estadisticas["Score maximo"]}")
        print(Fore.LIGHTMAGENTA_EX + f"Score minimo: {lista_estadisticas["Score minimo"]}")
        print(Fore.LIGHTGREEN_EX + f"Porcentaje de perfiles adultos: {lista_estadisticas["Porcentaje de perfiles adultos"]:.2f}%")
        print(Fore.LIGHTBLUE_EX + f"Porcentaje de perfiles adolescentes: {lista_estadisticas["Porcentaje de perfiles adolescentes"]:.2f}%")
        print(Fore.LIGHTBLACK_EX + f"Porcentaje de perfiles infantiles: {lista_estadisticas["Porcentaje de perfiles infantiles"]:.2f}%")
        print(Fore.LIGHTCYAN_EX + f"Usuario con mayor duración de película: {lista_estadisticas["Mayor duracion"]}")
        print(Fore.LIGHTRED_EX + f"Usuario con menor duración de película: {lista_estadisticas["Menor duracion"]}")
        print(Fore.LIGHTWHITE_EX + f"Promedio de scores: {lista_estadisticas["Promedio de score"]:.2f}")





from colorama import Fore

def cargar_nuevo_usuario() -> bool:
    """Solicita al usuario confirmar si desea cargar un nuevo usuario.

    Returns:
        bool: True si desea continuar, False en caso contrario.
    """
    while True:
        continuar = input("¿Desea continuar? (Y/N): ").lower()
        
        if continuar == "y":
            return True
        elif continuar == "n":
            return False
        else:
            print("Opción inválida, vuelva a intentarlo.")

def nombre_usuario():
    """solicita al usuario un nombre
    
    Returns:
        str: el nombre del usuario que ingresaron
    """
    nombre = input(Fore.LIGHTYELLOW_EX + "Ingrese su nombre: ")
    return nombre

def validar_edad():
    """
    Solicita y valida la edad ingresada por el usuario.

    Returns:
        int: Edad válida ingresada por el usuario.
    """
    edad = int(input("Ingrese su edad: "))

    if edad > 6 and edad < 100:
        return edad
    else:
        print("Edad inválida. Debe ser mayor a 5 y menor a 100.")
        return validar_edad()

def genero_pelicula():
    """
    Solicita y valida el género de película ingresado por el usuario.

    Returns:
        str: Genero valido ingresado por el usuario.
    """
    genero = input(Fore.RED + "Ingrese el género que quiere ver (terror, comedia, drama): ").lower()
    
    if genero == "terror" or genero == "comedia" or genero == "drama":
        return genero
    else:
        print("Género inválido. Intente nuevamente.")
        return genero_pelicula()

def epoca_pelicula():
    """solicita al usuario que ingrese la epoca de la pelicula que quiere ver (moderno, clasico)
    
    Returns:
        str: el genero elegido por el usuario
    """
    print(Fore.MAGENTA +"¡TENGA EN CUENTA QUE LAS PELICULAS MENORES A LOS AÑOS 1960 SON CONSIDERADOS CLASICOS, PELIS MAYORES A ESE AÑO SON CONSIDERADAS MODERNAS!")
    epoca = int(input(Fore.GREEN + "Ingrese el año aproximado que desee ver la pelicula: "))
    if epoca < 1895 or epoca > 2026:
        print("Año inválido. Ingrese un año entre 1895 y 2026.")
        return epoca_pelicula()

    elif epoca > 1960:
        epoca = "moderno"

    else:
        epoca = "clasico"

    return epoca

def idioma_pelicula():
    """solicita el idioma que prefiere el usuario para ver la pelicula (español, ingles)
    
    Returns:
        str: el idioma ingresado por el usuario
    """
    idioma = input(Fore.YELLOW + "Ingrese el idioma que quiere ver (español, ingles): ").lower()
    if idioma == "español" or idioma == "ingles":
        return idioma
    else:
        print("Idioma no disponible, porfavor seleccione alguna de los dos idiomas disponibles.")
        return idioma_pelicula()

def duracion_pelicula():
    """le pide al usuario ingresar una duracion maxima en minutos para ver la pelicula
    
    Returns:
        int: la duracion de la pelicula ingresada por el usuario
    """
    duracion = int(input(Fore.BLUE + "Ingrese la duración maxima de la película en minutos: "))
    if duracion > 60:
        return duracion
    else:
        print("Ingrese una duracion valida")
        return duracion_pelicula()

def tipo_pelicula():
    """solicita ingresar el tipo de pelicula que quiere ver (animada, live-action)
    
    Returns:
        str: el tipo de pelicula que ingreso el usuario
    """
    tipo = input(Fore.MAGENTA + "Ingrese el tipo de película (animada, live-action): ").lower()
    if tipo == "animada" or tipo == "live-action":
        return tipo
    else:
        print("Ingrese un tipo valido.")
        return tipo_pelicula()

def popularidad_pelicula():
    """se le pregunta al usuario si prefiere una pelicula que sea popular o poco conocida
    
    Returns:
        str: se ingresa el tipo de popularidad que eligio el usuario
    """
    popularidad = input(Fore.GREEN + "¿Prefiere una película popular o poco conocida? ").lower()
    if popularidad == "popular" or popularidad == "poco conocida":
        return popularidad
    else:
        print("Ingrese una popularidad valida.")
        return popularidad_pelicula()

def tono_pelicula():
    """se le pregunta al usuario si prefiere un tono tranquilo o intenso
    
    Returns:
        str: ingresa el tono que prefiera el usuario
    """
    tono = input(Fore.WHITE + "¿Qué tono prefiere? (tranquilo o intenso): ").lower()
    if tono == "tranquilo" or tono == "intenso":  
        return tono
    else:
        print("Ingrese un tono valido.")
        return tono_pelicula()

def calificacion_pelicula():
    """se le solicita que ingrese una calificacion minima de la pelicula que quiera ver el usuario

    Returns:
        int: la calificacion de la pelicula ingresada por el usuario
    """
    calificacion = int(input(Fore.LIGHTYELLOW_EX + "Ingrese la calificación mínima de la película (1 a 10): "))
    if calificacion < 1 or calificacion > 10:
        print("Ingrese una calificacion valida.")
        return calificacion_pelicula()
    else:
        return calificacion



import os
from graficos import *
from usuarios import *

def seleccionar_opcion(opciones: list) -> int:
    for i in range(0, len(opciones), 1):
        print(f"{i+1}. {opciones[i]}")

    opcion = int(input("Ingrese una opcion: "))
    return opcion

def main():
    print("Bienvenido a CineMood! 🍿🎬")
    lista_opciones = [
        "Cargar usuario y generar recomendaciones 👤",
        "Ver datos de un usuario 🔍",
        "Ver estadísticas y porcentajes 📊",
        "Ver perfiles de usuarios 🎭",
        "Ver recomendaciones de un usuario 🎬",
        "Ver gráficos 📈",
        "Salir 👋"
        ]
    lista_usuarios = cargar_usuarios_json("usuarios.json")
    reglas = cargar_reglas_json("reglas.json")
    while True:
        opcion = seleccionar_opcion(lista_opciones)
        match opcion:
            case 1:
                usuario = crear_usuario()
                procesar_usuario(usuario, reglas)
                lista_usuarios.append(usuario)
                guardar_usuarios_json(lista_usuarios, "usuarios.json")
                guardar_datos_csv(lista_usuarios, "datos_usuario.csv")
                print(f"\nUsuario {usuario['nombre']} cargado y procesado.")
            case 2:
                datos_usuarios = cargar_usuarios_csv("datos_usuario.csv")
                registro = seleccionar_usuario(datos_usuarios)
                if registro:
                    mostrar_datos_csv(registro)
            case 3:
                estadisticas = calcular_estadisticas(lista_usuarios)
                salidas_estadisticas(estadisticas)
            case 4:
                mostrar_perfiles(lista_usuarios)
            case 5:
                usuario = seleccionar_usuario(lista_usuarios)
                if usuario:
                    mostrar_recomendaciones_usuario(usuario)
            case 6:
                mostrar_graficos(lista_usuarios, reglas)
            case 7:
                print("🎬🍿¡Gracias por usar CineMood!🎬🍿")
                break
            case _:
                print("Opción inválida. Por favor, seleccioná una opción válida. ❌")
        os.system("pause")
        os.system("cls")
if __name__ == "__main__":
    main()
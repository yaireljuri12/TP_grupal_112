from estadisticas import *

def mostrar_grafico(lista_usuarios, grafico):
    """Dibuja un gráfico horizontal usando las categorías configuradas."""
    print("\n--- " + grafico["titulo"] + " ---")
    for categoria in grafico["categorias"]:
        cantidad = contar_categoria(
            lista_usuarios,
            grafico["ruta"],
            categoria["valor"],
        )
        barras = categoria["simbolo"] * cantidad
        print(f"{categoria['nombre']}: {barras} ({cantidad})")


def mostrar_graficos(lista_usuarios, reglas):
    """Muestra todos los gráficos definidos en la tabla de datos."""
    if not lista_usuarios:
        print("Todavía no hay datos para mostrar en los gráficos. ❌")
    else:
        for grafico in reglas["categorias_graficos"]:
            mostrar_grafico(lista_usuarios, grafico)


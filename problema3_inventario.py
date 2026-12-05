# Función que determina la cantidad exacta a pedir según el stock
def calcular_pedido(actual, minimo):
    if actual < minimo:
        return minimo - actual
    else:
        return 0


# Matriz de inventario: [Código, Nombre, Stock actual, Stock mínimo requerido]
inventario = [
    ["P01", "Teclado", 5, 12],
    ["P02", "Mouse", 20, 15],
    ["P03", "Monitor", 8, 10],
    ["P04", "Camara", 12, 20],
    ["P05", "USB", 7, 18]
]

print("--- REPORTE DE REABASTECIMIENTO ---")

# Ciclo para recorrer cada artículo de la matriz
for fila in inventario:
    codigo = fila[0]
    nombre = fila[1]
    actual = fila[2]
    minimo = fila[3]

    # Llamamos a la función para obtener la cantidad a solicitar
    pedir = calcular_pedido(actual, minimo)

    # Mostramos el resultado en pantalla
    print(f"[{codigo}] Artículo: {nombre} | Cantidad a solicitar: {pedir}")
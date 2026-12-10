# Fase 5 - Evaluación Final POA
# Problema 3: Reabastecimiento de inventario
# Estudiante: Derlin Yissel Caro Bautista

# Matriz de inventario: [Código, Nombre, Stock actual, Stock mínimo requerido]
inventario = [
    ["A001", "Teclado", 5, 10],
    ["A002", "Mouse", 20, 15],
    ["A003", "Monitor", 2, 8],
    ["A004", "Cable HDMI", 12, 12],
    ["A005", "Memoria USB", 3, 10],
    ["A006", "Impresora", 7, 4],
]


def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """Devuelve la cantidad exacta que se debe pedir de un artículo."""
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


# Programa principal
print("INFORME DE REABASTECIMIENTO")
print("-" * 40)

for articulo in inventario:
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad = calcular_cantidad_a_pedir(stock_actual, stock_minimo)

    print(f"{codigo} - {nombre}: pedir {cantidad} unidades")

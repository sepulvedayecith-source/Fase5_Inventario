
# Sistema de reposicion de inventario

# Datos iniciales de los articulos
inventario = [
    ["A001", "Arroz", 5, 20],
    ["A002", "Aceite", 12, 15],
    ["A003", "Azucar", 30, 20],
    ["A004", "Leche", 4, 10],
    ["A005", "Cafe", 10, 10]
]

# Funcion para calcular la cantidad que se debe pedir
def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

# Mostrar el informe de reposicion
print("SISTEMA DE REPOSICION DE INVENTARIO")
print("-----------------------------------")

for articulo in inventario:
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad = calcular_pedido(stock_actual, stock_minimo)

    print("Articulo:", nombre)
    print("Codigo:", codigo)
    print("Cantidad a solicitar:", cantidad)
    print("-----------------------------------")

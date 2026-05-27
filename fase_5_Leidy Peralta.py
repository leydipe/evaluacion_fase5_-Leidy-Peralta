print("Buen Dia")
print("Mi nombre es: Leidy Paola Peralta Fuquene")
print("Mi grupo es (213022A_2201)")
print("Ingenieria de sistemas")
#uditar el inventario y decidir qué artículos necesitan ser reabastecidos
#esto por una matriz en una matriz: [Código Artículo, Nombre, Stock Actual, Stock Mínimo Requerido
articulos = [
    [1., "puntillas", 5, 30],
    [2., "martillo", 15, 10],
    [3., "destornillador", 3, 28],
    [4., "cables", 7, 7],
    [5., "alicates", 2, 12]
]

# Función para calcular la cantidad que se va a rebastecer
def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

# Mostrar lista de pedidos
print("Lista de pedido a realizar y el stock actual:")

for articulo in articulos:
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)

    print(f"Artículo: {nombre}  Cantidad a pedir: {cantidad_pedir}")
    print(f"Stock actual: {stock_actual}")

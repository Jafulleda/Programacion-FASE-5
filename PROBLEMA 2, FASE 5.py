# Matriz del menú:
# [Nombre del Producto, Categoría, Precio Base]

menu = [
    ["Hamburguesa", "Comida Rápida", 25000],
    ["Pizza", "Comida Rápida", 32000],
    ["Ensalada César", "Saludable", 18000],
    ["Sushi", "Japonesa", 45000],
    ["Pasta Alfredo", "Italiana", 38000],
    ["Jugo Natural", "Bebida", 12000]
]

# Variables de la promoción
categoria_objetivo = "Comida Rápida"
umbral_precio = 30000

# Función para calcular el precio final
def calcular_precio_final(categoria, precio_base):
    
    # Aplicar 15% de descuento
    if categoria == categoria_objetivo and precio_base > umbral_precio:
        descuento = precio_base * 0.15
        precio_final = precio_base - descuento
    else:
        precio_final = precio_base
    
    return precio_final

# Mostrar resultados
print("MENÚ DEL RESTAURANTE")
print("-" * 50)

for producto in menu:
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]
    
    precio_final = calcular_precio_final(categoria, precio_base)
    
    print(f"Producto: {nombre}")
    print(f"Categoría: {categoria}")
    print(f"Precio Base: ${precio_base}")
    print(f"Precio Final: ${precio_final}")
    print("-" * 50)
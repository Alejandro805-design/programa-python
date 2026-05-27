# Matriz del menú
menu = [
    ["Bandeja Paisa",   "Plato fuerte", 28000],
    ["Ajiaco",          "Plato fuerte", 25000],
    ["Limonada",        "Bebida",       8000],
    ["Jugo de Mango",   "Bebida",       7000],
    ["Cheesecake",      "Postre",       12000],
    ["Brownie",         "Postre",       9000],
]

# Función para calcular precio final
def calcular_precio_final(producto, categoria_objetivo, umbral):
    categoria = producto[1]
    precio    = producto[2]

    if categoria == categoria_objetivo and precio > umbral:
        precio_final = precio * 0.85
    else:
        precio_final = precio

    return precio_final

# Parámetros de la promoción
categoria_objetivo = "Plato fuerte"
umbral = 20000

# Mostrar resultados
print(f"{'Producto':<20} {'Precio Base':>12} {'Precio Final':>13}")
print("-" * 47)

for producto in menu:
    precio_final = calcular_precio_final(producto, categoria_objetivo, umbral)
    print(f"{producto[0]:<20} ${producto[2]:>10,.0f} ${precio_final:>11,.0f}")
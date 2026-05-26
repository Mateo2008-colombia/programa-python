# Módulo (función) para calcular el precio final de un producto
# Recibe: categoría del producto, precio base, la categoría objetivo y el umbral definido
def calcular_precio_final(categoria_actual, precio_base, categoria_objetivo, umbral):
    # Lógica de Negocio: Aplicar 15% de descuento si cumple categoría y supera el umbral [1], [4]
    if categoria_actual.lower() == categoria_objetivo.lower() and precio_base > umbral:
        descuento = precio_base * 0.15
        return precio_base - descuento
    else:
        # Mantener el precio base si no se cumplen las condiciones [1], [4]
        return precio_base

def main():
    # Matriz: [Nombre del Producto, Categoría, Precio Base]
    # Requisito: Al menos 6 productos de diversas categorías [1], [2]
    menu = [
        ["Pasta Carbonara", "Plato Fuerte", 35000],
        ["Limonada Natural", "Bebida", 8000],
        ["Ceviche de Camarón", "Entrada", 28000],
        ["Filete de Salmón", "Plato Fuerte", 52000],
        ["Vino de la Casa", "Bebida", 45000],
        ["Tiramisú", "Postre", 15000]
    ]

    print("--- GESTIÓN DE PRECIOS Y PROMOCIONES ---")
    
    # Entradas para definir la promoción dinámica
    categoria_promo = input("Ingrese la categoría para aplicar la promoción: ")
    umbral_precio = float(input("Ingrese el umbral de precio base: "))

    print("\n" + "="*65)
    print(f"{'PRODUCTO':<20} | {'CATEGORÍA':<15} | {'BASE':<10} | {'FINAL':<10}")
    print("="*65)

    # Estructura repetitiva para procesar la matriz [3]
    for producto in menu:
        nombre = producto[0]
        categoria = producto[1]
        precio_base = producto[2]

        # Llamado al módulo de cálculo según los requisitos [2]
        precio_final = calcular_precio_final(categoria, precio_base, categoria_promo, umbral_precio)

        # Salida: Mostrar producto, precio base y precio final [1], [4]
        print(f"{nombre:<20} | {categoria:<15} | {precio_base:<10.0f} | {precio_final:<10.0f}")
    
    print("="*65)

if __name__ == "__main__":
    main()
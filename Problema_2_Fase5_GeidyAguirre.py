# FASE 5 - EVALUACION FINAL POA
# Curso: Fundamentos de Programacion
# Problema 2: Aplicacion de descuentos a productos de un restaurante
# Estudiante: Geidy Yuliana Aguirre Varon
# Grupo: 213022_1142

# Matriz: Nombre del producto, Categoria, Precio base
menu = [
    ["Bandeja paisa", "Plato fuerte", 28000],
    ["Lasana", "Plato fuerte", 24000],
    ["Hamburguesa", "Comida rapida", 22000],
    ["Pizza personal", "Comida rapida", 18000],
    ["Ensalada de frutas", "Postre", 14000],
    ["Jugo natural", "Bebida", 8000],
    ["Sopa del dia", "Plato fuerte", 20000],
    ["Pollo a la plancha", "Plato fuerte", 19000]
]

CATEGORIA_OBJETIVO = "Plato fuerte"
UMBRAL_PRECIO = 20000
PORCENTAJE_DESCUENTO = 0.15


def calcular_precio_final(categoria, precio_base):
    """Calcula el precio final aplicando el descuento cuando corresponde."""
    if categoria == CATEGORIA_OBJETIVO and precio_base > UMBRAL_PRECIO:
        descuento = precio_base * PORCENTAJE_DESCUENTO
        return precio_base - descuento
    return precio_base


def mostrar_menu_con_promocion(lista_productos):
    """Muestra el precio base y el precio final de cada producto."""
    print("=" * 82)
    print("       RESTAURANTE SABOR Y TRADICION")
    print("              MENU CON PROMOCIONES")
    print("=" * 82)
    print(f"{'PRODUCTO':<24}{'CATEGORIA':<20}{'PRECIO BASE':>17}{'PRECIO FINAL':>19}")
    print("-" * 82)

    for producto in lista_productos:
        nombre, categoria, precio_base = producto
        precio_final = calcular_precio_final(categoria, precio_base)
        print(
            f"{nombre:<24}{categoria:<20}"
            f"${precio_base:>16,.0f}${precio_final:>18,.0f}"
        )

    print("=" * 82)
    print(
        f"Promocion: {PORCENTAJE_DESCUENTO * 100:.0f}% "
        f"para la categoria '{CATEGORIA_OBJETIVO}' "
        f"con precio base mayor a ${UMBRAL_PRECIO:,.0f}."
    )


if __name__ == "__main__":
    mostrar_menu_con_promocion(menu)

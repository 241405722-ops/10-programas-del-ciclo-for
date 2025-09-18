#programa9
#paloma_guadalupe_cibrian_ramos
descripciones = []
cantidades = []
precios = []

for i in range(10):
    desc = input(f"Producto {i + 1} - Descripción: ")
    cant = int(input("Cantidad: "))
    precio = float(input("Precio: "))

    descripciones.append(desc)
    cantidades.append(cant)
    precios.append(precio)

print("\nListado de productos:")
for i in range(10):
    print(f"{cantidades[i]}\t{descripciones[i]}\t${precios[i]:.2f}")
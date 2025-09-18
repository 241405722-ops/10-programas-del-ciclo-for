#programa10
#paloma-guadalupe_cibrian_ramos
nombres = []
telefonos = []
correos = []
for i in range(15):
    nombre = input(f"Nombre {i + 1}: ")
    telefono = input("Teléfono: ")
    correo = input("Correo: ")
    nombres.append(nombre)
    telefonos.append(telefono)
    correos.append(correo)
print("\nDirectorio:")
for i in range(15):
    print(f"{i+1}. {nombres[i]} - {telefonos[i]} - {correos[i]}")

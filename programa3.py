#programa3
#paloma_guadalupe_cibrian_ramos
total=0
for i in range(10):
    cantidad=int(input("cantidad_del_producto{i+1}"))
    precio=float(input("precio_del_producto{i+1}"))
    total+=cantidad*precio
    print("total de la compra es",total)
#programa8
#paloma_guadalupe_cibrian_ramos
positivos=0
negativos=0
for i in range(20):
    numero=float(input(f"ingrese el numero {i+1}"))
    if numero>0:
        positivos+=1
    elif numero<0:
        negativos+=1
        #si es 0,no cuenta como positovo ni negativo
        print("cantidad de numeros positivos",positivos)
        print("cantidad de numeros negativos",negativos)
        print("total de positivos es",positivos)
        print("total de negativos es",negativos)
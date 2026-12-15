edad = 18
tiene_entrada = False

if tiene_entrada and edad >=18:
    print("Puedes entrar")

elif edad >=18 and not tiene_entrada:
    print("primero compra una entrada para pasar")

elif edad< 18:
    print("solo mayores de edad permitidos")

else:
    print("no se permiten drogas")
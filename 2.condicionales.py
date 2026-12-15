#Daño en un juego
daño_causado =100

if daño_causado >100:
        print("Felicidades has asestado un critico")

elif  daño_causado >=50 and daño_causado <=100:
                print("ataque normal")

elif daño_causado <50 and daño_causado>0:
        print("ataque debil")

elif daño_causado ==0:
        print("ataque fallido")

else:
        print("no deberia pasar eso")
     



         

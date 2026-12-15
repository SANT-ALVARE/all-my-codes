#variables con tipos de datos
ejercicio = "sentadillas"        #dato str (texto)
series = 6                       #dato int (numero sin decimales)
peso = 40.5, "y", 45.5                #dato float (numero con decimales)
completado = False               #dato bool (para decir que si o no)

#imprimir o mostrar en el terminal
print("hoy toca hacer", ejercicio)
print("haras", series, "series con", peso, "Kg")

#uso de operadores pa sumar datos
series_totales = series + 2
print("si te sientes con energia haras", series_totales, "series.")
print("resta:", 5-2)
print("suma:", 2+1)
print("multiplicacion", 3*1)
print("division", 6/2)
print("igual", 6==6)

#true and false
print("terminaste las", ejercicio,"?", completado)

if completado:
        print("enhorabuena")

else:
        print("animos 1 mas")

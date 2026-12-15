tiene_mensualidad = False
edad = 18
esta_lesionado = False

if tiene_mensualidad and edad >=18 and not esta_lesionado:
    print("A darle con todo")

elif esta_lesionado or edad <18:
    print("Por tu seguridad consulta a un instructor antes")

elif not tiene_mensualidad:
    print("primero pasa a renovar tu plan")

else:
    print("Acceso denegado")
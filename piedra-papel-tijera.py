opciones=["papel","tijera","piedra"]

import random

usuario_punto=0
pc_puntos=0

while True:
    pc= random.choice(opciones)
    usuario= input("elige papel, tijera o piedra: ")   
    usuario=usuario.lower()
    if usuario == "salir":
            break
    if usuario not in opciones:
        print("Opción inválida")
        continue

   
    if usuario == pc:
        
        print("es un empate")
        print("ammbos elijieron: ",usuario ,pc)

    elif (usuario =="piedra" and pc =="tijera") or\
        (usuario =="papel" and pc == "piedra") or \
        (usuario =="tijera" and pc =="papel" ):
        print("ganaste :)")
        print("la pc elijio: ",pc)
        usuario_punto+=1
    else:
        print("perdiste :(")
        print("la pc eligio:", pc)
        pc_puntos+=1


   



print("tus puntos son:",usuario_punto)
print("los puntos de la pc son: ",pc_puntos)



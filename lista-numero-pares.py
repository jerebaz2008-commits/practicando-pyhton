print("hola mundo")

palabra= input("ingrese una palabra:" )
co={}

for letra in palabra:
    if letra in co:
        co[letra] += 1

    else:
        co[letra] = 1

for letra in co:
    print(letra,":", co[letra])
    
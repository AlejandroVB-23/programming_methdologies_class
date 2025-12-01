"""
Estructura basica del bucle while

conditionaln -> bool

while conditional:
    actions

"""
# While Infinite 
while True: # While ifnito
    try:
        number = int(input("Escribe un numero entre 25 y 50 "))
        if number >= 25 and number <= 50:
            print("Estas dentro del rango")
            break
        else:
            print("Nopa, otro numero")
    except ValueError:
        print("Caracter Invalido, ingresa un numero")
    except KeyboardInterrupt:
        print("\nSe interrumpio el codigo por el usuario")
        break
        
print("Claro que si pa")


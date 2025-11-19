cars = ["audi", "bmw", "volvo", "tesla", "toyota"]
for car in cars:
    if car == "bmw" or car == "tesla":
        print(car.upper())
    else: 
        print(car.lower())

# El condicional es el corazon del if 
# Ejemplos de condicionales

# Condicional True
car_1 = 'bmw'
print("Condicional que regresa un true:", car_1 == 'bmw')

# Condicional False
car_2 = 'Audi'
print("Condicional que regresa False: ", car_2 == 'audi')

car_3 = 'Audi'
print(car_3.lower() == 'audi')

# Condicional != para determinar desigualdad
requested_toppin = 'mushrooms'
if requested_toppin != 'anchovies':
    print('Hold the anchovies')

# Comparaciones Númericas
age = 18
print(age==18) # True

answer = 17
if answer != 42:
    print("Esa no es la respuesta correcta")

age = 19
print(age<21) # True
print(age<=21) # True
print(age>21) # False
print(age>=21) # False

# Condicional multiples 
age_0 = 22
age_1 = 18

print(age_0>=21 and age_1>21) # False 
print(age_0>=21 and age_1>=28) #True

# Operacion Logica

print(age_0>=22 or age_1>21) #True
print(age_0>=23 or age_1>21) #False 

# Preguntarme si un valor esta en una lista 
cars = ["micro", "vocho", "tsuru", "tsubaro"]
print("vocho" in cars) # True
print("chevy" in cars) # False 

# Preguntarnos si un valor no esta en la lista
alumnos = ["victor", "ana", "maiki", "gera"]
user = 'josue'

print(user not in alumnos) #True
print('maiki' not in alumnos) #False 

"""
    Programa para pedir la edad a un usuario
    que diga si el usuario es menor de edad
    o mayor de edad 
    -----------------------------PROGRAMA--------------------------------
"""

age = 0

try: 
    age = int(input("Dime tu edad: "))
except Exception as err:
   age = -1


if age >= 18 and age <= 100:
    print("Eres mayor de edad")
elif age < 18 and age >= 0:
    print("Eres menor de edad")
elif age > 100:
    print("Tienes un siglo vivo")
else:
    print("Cometiste un error")


"""
    Ejercicio
        Elabora un programa que contemple lo siguiente:
            -Si la edad es menor que 4 anos , la entrada es gratuita
            -Si la edad esta dentro de (4 y 18] anos (inclusivo) el costo es de $200
            -Costo para alguien mayor que 18 $500
-----------------------------EJERCICIO--------------------------------

"""
try: 
    age_3 = int(input("Edad: "))
except:
    age_3 = -1

if age_3 <= 4: 
    print("Entras gratis")
elif age_3 > 4 and age_3 <= 18:
    print("Son 200 bochas")
elif age_3>18:
    print("Son 500 bochas")
else:
    print("Cometiste un error")


# Multiple if-elif-else blocks
# else en ocasiones se puede omitir 
# Como se va ejecutando el if-elif-else

## Multiple conditions
guisos = ["deshebrada", "salsa verde", "picadillo"]
if "deshebrada" in guisos:
    print("Hay desebrada".upper())
if "salsa verde" in guisos: 
    print("hay salsa verde".swapcase())
if "mole" not in guisos:
    print("no hay mole".title())

guisos = ["deshebrada", "salsa verde", "picadillo"]
if "deshebrada" in guisos:
    print("hay deshebrada")
elif "salsa verde" in guisos:
    print("pene")
elif "mole" in guisos:
    print("no hay moleson")



# Listas vacias 
guisos = []
if guisos: # Se pregunta si guiso tiene algo
    print("hay guisos")
else:
    print("No hay guisos")


# Utilizando dos listas 
guisos_disponibles = ["salsa verde", "deshebrada", "picadillo"]
guisos_a_ordenar = ["salsa verde", "deshebrada", "picadillo"]


print("Que guiso quieres")
for guiso in guisos_a_ordenar:
    if guiso in guisos_disponibles:
        print(f"Si hay {guiso}")
    else:
        message_no_guiso = f"""
    Cafe Jaguares
        No hay {guiso} we
"""
        print(message_no_guiso)
print("Haciendo pedido")
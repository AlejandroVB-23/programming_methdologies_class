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

# Datos Booleanos 
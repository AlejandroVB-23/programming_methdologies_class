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
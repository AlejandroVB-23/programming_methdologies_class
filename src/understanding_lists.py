#LISTAS
"""
    Las listas nos permiten almacenar informacion en un lugar "la cantidad que tengas": ya sean pocos elementos  
    o millones de elementos.

    Se recomienda nombrar una variable del tipo lista en PLURAL, los elementos enn una lista se separan por comas","
"""
#Definir una lista
bycicles = ['trek','cannondale',"redline","giant",]
print(bycicles, type(bycicles))

""" En programacion en matrices se comienza desde 0
Ejemplo:
trek= 0
cannondale= 1
y asi
"""
#Acceder a elementos de una lista
print(bycicles[0].title(),type(bycicles[0]))
#Acceder a un elemento de la lista desde el final
print(bycicles[-1].title(),type(bycicles[-1]))
print(bycicles[-2].title(),type(bycicles[-2]))
print(bycicles[-4].title(),type(bycicles[-4]))


motorcycles = ["honda", "yamaha", "suzuki"]
print(motorcycles)

motorcycles.append("ducati")
print(motorcycles)

"El metodo append() agrega elementos al final de una lista "

#Crear una lista vacia y luego agregar elementos
cars = []
print("Lista de carros:", cars)
cars.append("bmw")
print("Lista de carros:", cars)
cars.append("audi")
print("Lista de carros:", cars)
cars.append("toyota")
print("Lista de carros:", cars)

#Agregar elementos en una posicion especifica 
motorcycles = ["honda", "yamaha", "suzuki "]
print("Lista de motocicletas:", motorcycles)
motorcycles.insert(0, "ducati")
print("Lista de Motos", motorcycles)


#Eliminar elementos usando del 
print("Lista original de motos:", motorcycles)
del motorcycles[0]
print("Lista de motos borrada:", motorcycles)


print("-------------POP------------------")
#Eliminar un elemento usando pop()

print("Lista original de motocicletas: ", motorcycles)
popped_motorcycle = motorcycles.pop()
print("Lista de motos despues de usar pop: ", motorcycles)
print( "Motocicleta eliminda: ", popped_motorcycle)

#Eliminar en posicion especifica usando pop()
second_motorcycle = motorcycles.pop(0)
print("Lista de motos despues de pop inicial: ", motorcycles)
print("Moto eliminada: ", second_motorcycle)

#Eliminar elementos de una lista por valor
motorcycles=["mortalika", "ducati", "hd"]
print(motorcycles)
motorcycles.remove("ducati")
print(motorcycles)

#Ordenar Listas
cars=["bmw", "toyota", "kia", "ford"]
print(cars)
cars.sort()
print(cars)

cars.sort(reverse=True)
print(cars)

print(len(cars))

laptops=["hp", "asus", "lenovo", "dell"]
print(laptops)
laptops.reverse()
print(laptops)


sorted_laptops=sorted(laptops)
print(sorted_laptops)


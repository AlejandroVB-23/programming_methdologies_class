"""
Las listas también almacenan números y de hecho son ideales para 
eso. Python ofrece muchas herramientas que ayudan a trabajar de manera 
eficiente las listas de números.
"""

# Método range()
# Nos ayuda a generar fácilmente series de números
# Ejemplo: 

for number in range(10):
    print(number)
first_10_numbers = list(range(10))
print(first_10_numbers)

print("Imprime los números del 1 al 4")
for number in range(1,5):
    print(number)

print("Imprime los números pares entre el 0 y el 10")
for number in range (0,11,2):
   print(number)
even_number = list(range(0,11,2))

print("Imprime la tabla del 5")
for number in range(0,51,5):
    print(number)
tabla_del_5 = list(range(0,51,5))

squares = []
for number in range(1,11):
    square = number**2
    squares.append(square)
print(squares)

# Otros metodos built-in
digits = [1,2,3,4,5,6,7,8,9,0]
print(max(digits)) # salida 0
print(min(digits)) # salida 9
print(sum(digits)) # salida 45 
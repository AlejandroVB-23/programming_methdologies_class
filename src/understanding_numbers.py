# Numbers-numericos enteros
"""
Integers
Los podemos sumar(+), restar(-), multiplicar(), dividir(/), elevar(*2, **3,..., etc.)
obtener el residuo de una division(%)
"""
number_1 = 35
number_2 = 15

sum = number_1 + number_2
difference = number_1 - number_2
mult = number_1 * number_2
cocient = number_1 / number_2
power = number_1**2
modulo = number_1%number_2


"""
type muestra el tipo de dato que es la variable, si es un entero, flotante, cadena de texto, etc.
"""
print("sum:", sum, type(sum))
print("difference:", difference, type(difference))
print("multiplication:",mult, type(mult))
print("cocient:", cocient, type(cocient))
print("power (2):", power, type(power))
print("modulo:", modulo, type(modulo))


"""
Python respeta la jerarquia de operaciones matematicas.
2 + 3 * 5 = 17
(2 + 3) * 5 = 25

"""
#Floats -  numericos reales
"""
Los podemos sumar(+), restar(-), multiplicar(), dividir(/), elevar(*2, **3,..., etc.)
obtener el residuo de una division(%)
Python llama float a cualquier numero con decimales 
"""

print("floats")
print(0.2+ 0.2)
print(0.2-0.2)
print(0.2*2)
print(0.1*2)

"""
 Tomar en cuenta que en ocasiones podemos obtener un
 numero arbitrario de numero decimales en la respuesta"}

 Eso pasa en muchos lenguajes de programacion pero no debemos preocuparnos
"""

print(0.2+0.1)
print(3*0.1)


# Imprimir la edad
"""
No se pueden concatenar strings y numeros

TypeError: Pasa cuando python no puede reconocer el tipo de información que se esta utilizando.
Built-in-Method
    - str()
"""
age = 33
message = " Charly tiene " + str(age) + " años"
print(message)

message_f= f"Charly tiene {age} años"
print(message_f)
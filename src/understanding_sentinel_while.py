#While con centinela
"""
    Sumar n numeros hasta q el usuario escriba exit
    Tambien decir cuantos numeros ingreso el usuario.
    Cual es el minimo y cual es el maximo
"""
print("\n Captua de Importas")
print("Ingresa 'exit' para salir")
counter = 0
sum_values  = 0.0
minimum = None
maximum = None 

while True:
    user_input = input("Ingresa una cantidad (MXN): ")
    if user_input == "exit":
        break
    
    try:
        quantity = float(user_input)
    except:
        print("Ingresa un valor valido")
        continue # No prosigue el codigo y regresa al inicio del while

    counter+=1 # Counter = counter + 1 (Contador)
    sum_values +=quantity # sum = sum + quantity (acumulador)

    if minimum is None or quantity < minimum:
        minimum = quantity
    if maximum is None or quantity > maximum:
        maximum = quantity
print(counter)
print(sum_values)
print(maximum)
print(minimum)
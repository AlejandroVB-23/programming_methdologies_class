message = "his"





""" 
    Los nombres de variables deben nombrarse solo con:
        -letras, números y guión bajo
        -deben comenzar con una letras o guión bajo pero no con números:
        (correcto) message_1 (incorrecto) 1_message
        - no utilizar espacios para separar palabras en variables
        - no utilizar palabras reservadas por python para nombrar variables
        - los nombres deben ser cortos, pero descriptivos
        - letras minúsculas
"""
#
python_message = "Hola amigo python"
print (python_message, "Charly")
print (python_message, "Mercury")
print (python_message, "Dylan")

print(python_message)

"""
    Traceback: Es un registro de donde el intérprete tuvo problemas al intentar ejecutar el código.

    ejemplo: 
        Traceback (most recent call last):
        File "C:/Users/aalej/Python_Projects/test_project_2/src/understandingvariables.py", line 23, in <module>
        print(python_mesage)
          ^^^^^^^^^^^^^
        NameError: name 'python_mesage' is not defined. Did you mean: 'python_message'?

    NameError: Siginfica que olvidamos establecer el valor de una variable antes de utilizar o que cometimos
    un valor al ingresar el nombre de la variable

"""
"""
Un string es a manera sencilla, una serie de carácteres
    
    En python todo lo que se ENCUENTRE DENTRO 
    DE COMILLAS SIMPLES '  ' O DOBLES COMILLAS " "
    es considerado un STRING.

    por ejemplo: 

        "Esto es un string"
        'Esto también es un string'

        'Le dije a mi amigo, "Python es mi lenguaje favorito"'
        " El lenguaje 'PYTHON' lleva el nombre en honor a Monty Python, no por la Serpiente"
"""

# STRINGS
name = "clase de programación"
print(name)
print()
print(name.title())

"""
    Un método es una acción que python
    puede realizar en un fragmento de datos o 
    sobre una variabñe.

    El punto (.) después de una variable string
    seguido del método title() dice que se 
    tiene que ejecutar el método title() de la 
    variable name.

    Todos los métodos van seguidos de paréntesis 
    porque en ocasiones necesitan información adicional
    para funcionar, lo cual iría dentro de los
    paréntesis.

    En esta ocasión el método .title() no requiere info adicional
    para su ejecución. 
"""

# OTROS MÉTODOS
print("Para Mayúsculas", name.upper())
print("Para minusculas", name.lower())

# CONCATENACIÓN DE STRINGS
first_name = "viejo"
last_name = "vanijo"
full_name = first_name + " " + last_name
print(full_name)

print("Hola", "¡" + full_name.title() + "!")
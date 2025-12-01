"""
Las funciones son bloques de codigo
disenadas para realizar una tarea especfica

Cuando queremos realizar la tarea que se ha definido 
en una funcion, simplemente lo que hay que hacer es 
"llamar" elnombredelafuncion que queremos ejecutar

"Definicion de una funcion" o "Sintaxis General de una funcion"

"""
# Palabra reservada "def" + nombre de la funcion + ()
def greeting_paulo():
    """
    Docstring for greeting paulo
    Esta funcion saluda a paulo
    """
    print("hola paulo")

"""
    Vamos a hacer una funcion que pida al usaurio
    first_name, middle_name, last_name

    La funcion debe regresar el nombre completo
"""


def create_full_name (first_name,  last_name, middle_name = ""): #Middle Name se define como opcional, se manda hasta el final de manera forsoza 
    full_name = f"{first_name} {middle_name} {last_name}"
    return full_name.title()

user_first_name = input("Escribe tu primer nombre ").strip().lower()
user_middle_name = input("Escribe tu segundo nombre ").strip().lower()
user_last_name = input("Escribe tu apellido ").strip().lower()

# Argumentos
print(create_full_name(
    user_first_name, 
    user_middle_name, 
    user_last_name))

#Argumentos Posicionales = Positional Arguments
generated_full_name = create_full_name(
    user_last_name,
    user_first_name, 
    user_middle_name, 
    )
print(generated_full_name)

# Argumentos Clave = Keyword Arguments
full_name_key = create_full_name(last_name=user_last_name,
                                 first_name=user_first_name,
                                 middle_name=user_middle_name)

# args, kwargs
# Como explorar archivos (Diccionarios, .txt, .yml, csv)
# args por consola (sys)
# cli - command linear interface 
# oop - oriented objects programming
# testing

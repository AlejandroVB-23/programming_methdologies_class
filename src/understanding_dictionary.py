# Simple dictionary
alien_0 = {'color': 'green', 'points': 5}
print(alien_0['color'])

# The most simple dictionary
alien_1 = {'color':'yellow'}

# Empty dictionary
alien_3 = {}

# Modifying values in a dictionary
alien_3 = {'color':'yellow'}
alien_3['color'] = 'blue'

# Adding new key-value pairs
alien_3['x_position'] = 0 
alien_3['y_position'] = 25

print(alien_3)

## Dictionary to store similar objects 
favorite_languages = {
    'jen': 'python',
    'sarah': 'c',
    'edward':'ruby',
    'phil':'pyhton',
}
print(f"Sarah favorite language is {favorite_languages['sarah']}")

# Looping through all key-value pairs

for key, value in favorite_languages.items():
    print(f"{key.title()}'s favorite langauge \
is {value.title()}")
    
covenant_grunts = {
    "color": "naranja", 
    "height": "small",
    "weapon": "plasma-gun",
    "hit-points": 1,
    "health": 3,
    "points": 1,
}

covenant_sangheilis = {
    "color": "purple",
    "height": "big",
    "weapon": "plasma-sword",
    "hit-points": 6,
    "health": 6,
    "points": 1
}

covenant_jackals = {
    "color": "green",
    "height": "medium",
    "weapon": "plasma-gun",
    "hit-points": 3,
    "health": 4,
    "points": 2,
}

for key, value in covenant_sangheilis.items():
   print(key,value)


#NESTING    
#Estudiar - Listas de diccionarios
#Estudiar - Listas en diccionarios
#Estudiar - 

covenant = [
    covenant_grunts,
    covenant_jackals,
    covenant_sangheilis,
]

for aux in covenant:
    print("\nCovenant", aux)
    for key, value in aux.items():\
        print(key,value)

# Listas en Diccionarios
students = {
    "pablo": ["cars", "programar en python", "hacer chamba"],
    "gera": ["motos", "arduino", "no chamba"],
    "gerardo 2": ["America"],
}
print(students["gera"])



# Diccionario en diccionario
sensors = {
    "temperature": {
        "id": "temp_1",
        "location": "classroom_1",
        "value": 20
    },

    "humidity": {
        "id": "hum_1",
        "location": "clasroom_2",
        "value": 60,
    },
}

# Imprimir un valor dentro de un diccionario y dentro de un diccionario
print("Humidiy ID")
print(sensors["humidity"]["id"])

#Investigar el metodo get
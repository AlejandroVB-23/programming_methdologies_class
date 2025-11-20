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
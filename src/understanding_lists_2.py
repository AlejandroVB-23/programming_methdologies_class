"""
    Slicing a list
"""
players = ['charles', 'martina', 'florence', 'eli']
print("lista original: ", players)
print("Primeros 3")
print(players[0:3])

print("Slice:", players[1:4])
print("Slice:", players[:4])
print("Slice:", players[2:])
print("Slice:", players[-3:])

# Slicing en un for 
players = ['charles', 'martina', 'florence', 'eli']
print("Aqui se presentan los primers 3 jugadores")
for player in players[0:3]:
    print(player.title())

# Copiando una lista
players = ['charles', 'martina', 'florence', 'eli']

# players_2 = players <- ERROR, asi no se copia una lista
players_2 = players[:]
players_3 = list(players)
players_4 = players.copy()

cars = ["bwm", "toyota", "volkswagen", "porche"]
print(cars)
cars[0]="bmw" 
cars[3]="porsche"
print(cars)
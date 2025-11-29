# Taille de la grille
size = 1000

# Création de la grille 1000x1000, initialisée à 0
grid = [bytearray(size) for _ in range(size)]

# Liste des instructions
list_instructions = [
    ("turn on",  (887, 9),   (959, 629)),
    ("turn on",  (454, 398), (844, 448)),
    ("turn off", (539, 243), (559, 965)),
    ("turn off", (370, 819), (676, 868)),
    ("turn off", (145, 40),  (370, 997)),
    ("turn off", (301, 3),   (808, 453)),
    ("turn on",  (351, 678), (951, 908)),
    ("toggle",   (720, 196), (897, 994)),
    ("toggle",   (831, 394), (904, 860)),
]

# Fonction principale d'exécution 
def execute(grid, list_instructions, size=1000):
    for instr, (x1, y1), (x2, y2) in list_instructions:

        # Réorganisation des coordonnées
        x1, x2 = min(x1, x2), max(x1, x2)
        y1, y2 = min(y1, y2), max(y1, y2)

        # Parcours du rectangle
        for y in range(y1, y2 + 1):
            for x in range(x1, x2 + 1):
                # Appliquer l'opération selon l’instruction
                if instr == "turn on":
                    grid[y][x] += 1
                elif instr == "turn off":
                    if grid[y][x] > 0:
                        grid[y][x] -= 1
                elif instr == "toggle":
                    grid[y][x] += 2

    # Comptage final optimisé de la luminosité
    total_brightness = sum(sum(row) for row in grid)
    return total_brightness

# Exécution
result = execute(grid, list_instructions)
print("Total_brightness =", result)

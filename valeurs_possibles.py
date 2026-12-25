def valeurs_possibles(grille, ligne, col):
    possibles=[]
    for n in range (1, 10):
        if placement_valide(grille, ligne, col, n):
            possibles.append(n)
    return possibles

def trouver_conflits(grille):
    conflits = []
    for i in range (9):
        for j in range (9):
            val = grille[i][j]
            if val != 0:
                grille[i][j]=0
                if not placement_valide(grille, i, j, val):
                    conflits.append((i,j))
                grille[i][j] = val
    return conflits

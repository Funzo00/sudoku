def dans_colonne(grille, col, n):
    for i in range (9):
        if grille[i][col]==n:
            return True
    return False
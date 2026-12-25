def trouver_case_vide(grille):
    for i in range (9):
        for j in range (9):
            if grille[i][j]==0:
                return (i,j)
    return None
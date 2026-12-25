def grille_complete(grille):
    attendu = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    for i in range (9):
        if sorted(grille[i]) != attendu :
            return False
    for j in range (9):
        colonne = [grille[i][j]  for i in range (9)]
        if sorted (colonne) != attendu:
            return False
    for debut_l in range(0, 9, 3):
        for debut_c in range (0, 9, 3):
            bloc=[
                grille[i][j]
                for i in range (debut_l, debut_l + 3)
                for j in range (debut_c, debut_c + 3)
            ]
            if sorted (bloc) != attendu :
                return False
    return True
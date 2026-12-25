def resoudre(grille):
    case = trouver_case_vide(grille)
    if case is None:
        return True
    ligne , col = case
    for n in range (1,10):
        if placement_valide(grille, ligne, col, n):
            grille[ligne][col]=n
            if resoudre(grille):
                return True
            grille[ligne][col]=0
    return False

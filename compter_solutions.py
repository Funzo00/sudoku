def compter_solutions(grille, limite=2):
    case = trouver_case_vide(grille)
    if case is None:
        return 1
    ligne, col = case
    total = 0
    for n in range (1, 10):
        if placement_valide(grille, ligne, col, n):
            grille[ligne][col] = n
            total += compter_solutions(grille, limite)
            grille[ligne][col]=0
            if total >= limite:
                break
    return total
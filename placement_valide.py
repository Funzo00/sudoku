def placement_valide(grille, ligne, col, n):
    if dans_ligne(grille,ligne,n):
        return False
    if dans_colonne(grille,col,n):
        return False
    if dans_bloc(grille, ligne,col,n):
        return False
    return True
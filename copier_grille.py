def copier_grille(grille):
    copie=[]
    for ligne in grille:
        copie.append(ligne[:])
    return copie
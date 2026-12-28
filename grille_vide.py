def grille_vide():
    grille = []
    for i in range(9):
        ligne_actuelle = []
        for j in range(9):
            ligne_actuelle.append(0)
        grille.append(ligne_actuelle)
    return grille
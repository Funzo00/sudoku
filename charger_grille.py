def charger_grille(texte):
    grille = []
    for i in range(9):
        ligne = []
        for j in range(9):
            chiffre = int(texte[i*9+j])
            ligne.append(chiffre)
        grille.append(ligne)
    return grille

def grille_vers_texte(grille):
    texte = ""
    for i in range(9):
        for j in range(9):
            texte += str(grille[i][j])  
    return texte
def  dans_ligne(grille, ligne , n):
    for col in range (9):
        if grille[ligne][col]==n:
            return True 
    return False
def dans_bloc(grille, ligne, col, n):
    debut_l = (ligne//3)*3
    debut_c = (col//3)*3
    for i in range (debut_l, debut_l+3):
        for j in range (debut_c, debut_c+3):
            if grille[i][j]==n:
                return True
    return False
def afficher_grille(grille):r ligne in grille:
    print("    123    456   789")
    separateur="  +---+---+---+"
    for i in range(9):
        if i % 3 == 0:
            print(separateur)
        ligne= str(i + 1) + " |"
        for j in range(9):
            if grille[i][j] == 0:
                ligne= ligne+"."
            else:
                ligne= ligne+""+str(grille[i][j])
            if j % 3 == 2:
                ligne= ligne+"|"
        print(ligne)
    print(separateur)
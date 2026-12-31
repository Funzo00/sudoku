def compter_cases_vides(grille):
    total=0
    for ligne in grille:
        for case in ligne:
            if case==0:
                total+=1
    return total
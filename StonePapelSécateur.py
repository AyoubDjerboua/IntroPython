

def jeu(joueur1 : str,joueur2 : str) -> str :
    if joueur1 == joueur2:
        return "Egalité";
    elif joueur1 == "Feuille" and joueur2 == "Pierre" or  joueur1 == "Pierre" and joueur2 == "Ciseaux" or joueur1 == "Ciseaux" and joueur2 == "Feuille":
        print ("Choix du joueur 1 : " + joueur1);
        print ("Choix du joueur 2 : " + joueur2);
        return "Joueur 1 a gagné !"
    else:
        print("Choix du joueur 1 : " + joueur1);
        print ("Choix du joueur 2 : " + joueur2);
        return "Joueur 2 a gagné"

print(jeu("Pierre", "Feuille"))
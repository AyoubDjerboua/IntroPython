import random

def jeu() -> str :

    choixJoueur1 = input("Choix du joueur 1 : Pierre, Feuille, Ciseaux ?")
    choixJoueur1 = choixJoueur1.lower();
    choixJoueur2 = random.choice(["Pierre", "Feuille", "Ciseaux"])

    while True:
        if choixJoueur1 in ["pierre", "feuille", "ciseaux"]:
            break;
        else:
            print("Choix invalide, veuillez choisir entre Pierre, Feuille ou Ciseaux.");
            choixJoueur1 = input("Choix du joueur 1 : Pierre, Feuille, Ciseaux ?")

    if choixJoueur1 == choixJoueur2:
        return "Egalité";
    elif choixJoueur1 == "Feuille" and choixJoueur2 == "Pierre" or  choixJoueur1 == "Pierre" and choixJoueur2 == "Ciseaux" or choixJoueur1 == "Ciseaux" and choixJoueur2 == "Feuille":
        print ("Choix du joueur 1 : " + choixJoueur1);
        print ("Choix du joueur 2 : " + choixJoueur2);
        return "Joueur 1 a gagné !"
    else:
        print("Choix du joueur 1 : " + choixJoueur1);
        print ("Choix du joueur 2 : " + choixJoueur2);
        return "Joueur 2 a gagné"

print(jeu());
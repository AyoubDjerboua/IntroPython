nom : str = "Alice";
age : int = 31;
actif : bool = True;

#les commentaires en python se font avec un #
#les fonctions en python se font avec def
def saluer(nom: str)-> str:
    return f"Bonjour {nom}";

#fonction simple d'addition attendant des entiers en entrée et retournant un entier en sortie
def addition(a: int, b: int) -> int:
    return a+b;

#fonction qui retourne une chaîne de caractères ou None
def trouver(nom: str)-> str | None:
    if nom == "Alice":
        return "Alice est trouvée";
    else:
        return None;

#fonction qui affiche les scores d'une liste de noms
def afficher_scores(noms: list[str]) -> None:
    for nom in noms:
        print(nom);

#fonction qui affiche les lettres et leurs comptes à partir d'un dictionnaire
def compter(lettres: dict[str, int]) -> None:
    for lettre in lettres:
        print(lettres[lettre]);


def afficher(message: str) -> None:
    print(message);
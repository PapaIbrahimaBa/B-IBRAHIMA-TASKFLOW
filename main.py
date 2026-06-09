from utilisateur import inscrire_utilisateur, connecter_utilisateur
from affichage import afficher_menu_principal, vider_ecran

session = None

def menu_accueil():
    global session
    while True:
        print("\n========== TASKFLOW ==========")
        print(" 1. S'inscrire")
        print(" 2. Se connecter")
        print(" 0. Quitter")
        print("==============================")
        choix = input("Votre choix : ")

        if choix == "1":
            inscrire_utilisateur()
        elif choix == "2":
            session = connecter_utilisateur()
            if session:
                menu_principal()
        elif choix == "0":
            print("Au revoir !")
            break

def menu_principal():
    global session
    while True:
        afficher_menu_principal(session["nom_utilisateur"])
        choix = input("Votre choix : ")
        if choix == "0":
            session = None
            print("Déconnecté !")
            break

menu_accueil()
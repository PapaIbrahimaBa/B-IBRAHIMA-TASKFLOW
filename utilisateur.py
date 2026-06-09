import hashlib
from connexion import obtenir_connexion, fermer_connexion

def hasher_mdp(mot_de_passe):
    return hashlib.sha256(mot_de_passe.encode()).hexdigest()

def verifier_mdp(mot_de_passe_saisi, hash_stocke):
    return hasher_mdp(mot_de_passe_saisi) == hash_stocke

def inscrire_utilisateur():
    print("\n--- INSCRIPTION ---")
    nom = input("Nom d'utilisateur : ")
    email = input("Email : ")
    mdp = input("Mot de passe : ")
    mdp2 = input("Confirmer mot de passe : ")
    if mdp != mdp2:
        print("Les mots de passe ne correspondent pas !")
        return
    conn = None
    cursor = None
    try:
        conn = obtenir_connexion()
        cursor = conn.cursor()
        sql = "INSERT INTO UTILISATEUR (nom_utilisateur, email, mot_de_passe) VALUES (%s, %s, %s)"
        cursor.execute(sql, (nom, email, hasher_mdp(mdp)))
        conn.commit()
        print("Inscription réussie !")
    except Exception as e:
        print(f"Erreur : {e}")
    finally:
        if cursor: cursor.close()
        if conn: fermer_connexion(conn)

def connecter_utilisateur():
    print("\n--- CONNEXION ---")
    nom = input("Nom d'utilisateur : ")
    mdp = input("Mot de passe : ")
    conn = None
    cursor = None
    try:
        conn = obtenir_connexion()
        cursor = conn.cursor(dictionary=True)
        sql = "SELECT * FROM UTILISATEUR WHERE nom_utilisateur = %s"
        cursor.execute(sql, (nom,))
        user = cursor.fetchone()
        if user and verifier_mdp(mdp, user["mot_de_passe"]):
            print(f"Bienvenue {nom} !")
            return user
        else:
            print("Nom d'utilisateur ou mot de passe incorrect !")
            return None
    except Exception as e:
        print(f"Erreur : {e}")
        return None
    finally:
        if cursor: cursor.close()
        if conn: fermer_connexion(conn)
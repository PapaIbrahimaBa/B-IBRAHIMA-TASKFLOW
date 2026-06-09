from connexion import obtenir_connexion, fermer_connexion

def creer_etiquette(id_user):
    nom = input("Nom de l'étiquette : ")
    if not nom:
        print("Le nom est obligatoire !")
        return
    conn = None
    cursor = None
    try:
        conn = obtenir_connexion()
        cursor = conn.cursor()
        sql = "INSERT INTO ETIQUETTE (nom_etiquette, id_user) VALUES (%s, %s)"
        cursor.execute(sql, (nom, id_user))
        conn.commit()
        print("Étiquette créée !")
    except Exception as e:
        print(f"Erreur : {e}")
    finally:
        if cursor: cursor.close()
        if conn: fermer_connexion(conn)

def lister_etiquettes(id_user):
    conn = None
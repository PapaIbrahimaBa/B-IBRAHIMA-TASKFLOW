from connexion import obtenir_connexion, fermer_connexion

def ajouter_tache(id_user):
    print("\n--- AJOUTER UNE TACHE ---")
    titre = input("Titre (obligatoire) : ")
    if not titre:
        print("Le titre est obligatoire !")
        return
    description = input("Description (optionnelle) : ")
    date_echeance = input("Date écheance (AAAA-MM-JJ) ou vide : ")
    print("Priorité : 1.basse  2.normale  3.haute  4.urgente")
    choix = input("Votre choix : ")
    priorites = {"1":"basse","2":"normale","3":"haute","4":"urgente"}
    priorite = priorites.get(choix, "normale")

    conn = None
    cursor = None
    try:
        conn = obtenir_connexion()
        cursor = conn.cursor()
        sql = """INSERT INTO TACHE (titre, description, date_echeance, priorite, id_user)
                 VALUES (%s, %s, %s, %s, %s)"""
        date_echeance = date_echeance if date_echeance else None
        cursor.execute(sql, (titre, description, date_echeance, priorite, id_user))
        conn.commit()
        print("Tâche ajoutée !")
    except Exception as e:
        print(f"Erreur : {e}")
    finally:
        if cursor: cursor.close()
        if conn: fermer_connexion(conn)

def lister_taches(id_user):
    conn = None
    cursor = None
    try:
        conn = obtenir_connexion()
        cursor = conn.cursor(dictionary=True)
        sql = """SELECT t.*, c.nom_categorie FROM TACHE t
                 LEFT JOIN CATEGORIE c ON t.id_categorie = c.id_categorie
                 WHERE t.id_user = %s
                 ORDER BY FIELD(t.priorite,'urgente','haute','normale','basse'), t.date_echeance"""
        cursor.execute(sql, (id_user,))
        taches = cursor.fetchall()
        if not taches:
            print("Aucune tâche.")
            return
        print("\n--- MES TACHES ---")
        for t in taches:
            print(f"[{t['id_tache']}] {t['titre']} | {t['priorite']} | {t['statut']} | {t.get('date_echeance','')}")
    except Exception as e:
        print(f"Erreur : {e}")
    finally:
        if cursor: cursor.close()
        if conn: fermer_connexion(conn)

def supprimer_tache(id_user):
    lister_taches(id_user)
    id_tache = input("ID de la tâche à supprimer : ")
    confirmation = input("Confirmer suppression ? (o/n) : ")
    if confirmation != "o":
        return
    conn = None
    cursor = None
    try:
        conn = obtenir_connexion()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM TACHE WHERE id_tache = %s AND id_user = %s", (id_tache, id_user))
        conn.commit()
        print("Tâche supprimée !")
    except Exception as e:
        print(f"Erreur : {e}")
    finally:
        if cursor: cursor.close()
        if conn: fermer_connexion(conn)
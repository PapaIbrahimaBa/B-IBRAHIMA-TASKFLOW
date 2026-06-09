from connexion import obtenir_connexion, fermer_connexion

def creer_categorie(id_user):
    nom = input("Nom de la catégorie : ")
    if not nom:
        print("Le nom est obligatoire !")
        return
    print("Couleurs : rouge, vert, bleu, jaune, blanc")
    couleur = input("Couleur (laisser vide = blanc) : ")
    if not couleur:
        couleur = "blanc"
    conn = None
    cursor = None
    try:
        conn = obtenir_connexion()
        cursor = conn.cursor()
        sql = "INSERT INTO CATEGORIE (nom_categorie, couleur, id_user) VALUES (%s, %s, %s)"
        cursor.execute(sql, (nom, couleur, id_user))
        conn.commit()
        print("Catégorie créée !")
    except Exception as e:
        print(f"Erreur : {e}")
    finally:
        if cursor: cursor.close()
        if conn: fermer_connexion(conn)

def lister_categories(id_user):
    conn = None
    cursor = None
    try:
        conn = obtenir_connexion()
        cursor = conn.cursor(dictionary=True)
        sql = """SELECT c.*, COUNT(t.id_tache) as nb_taches
                 FROM CATEGORIE c
                 LEFT JOIN TACHE t ON c.id_categorie = t.id_categorie
                 WHERE c.id_user = %s
                 GROUP BY c.id_categorie"""
        cursor.execute(sql, (id_user,))
        categories = cursor.fetchall()
        if not categories:
            print("Aucune catégorie.")
            return []
        print("\n--- Mes catégories ---")
        for c in categories:
            print(f"  [{c['id_categorie']}] {c['nom_categorie']} ({c['couleur']}) - {c['nb_taches']} tâche(s)")
        return categories
    except Exception as e:
        print(f"Erreur : {e}")
        return []
    finally:
        if cursor: cursor.close()
        if conn: fermer_connexion(conn)

def supprimer_categorie(id_user):
    categories = lister_categories(id_user)
    if not categories:
        return
    id_cat = input("ID de la catégorie à supprimer : ")
    confirm = input("Confirmer la suppression ? (o/n) : ")
    if confirm != 'o':
        print("Annulé.")
        return
    conn = None
    cursor = None
    try:
        conn = obtenir_connexion()
        cursor = conn.cursor()
        sql = "DELETE FROM CATEGORIE WHERE id_categorie = %s AND id_user = %s"
        cursor.execute(sql, (id_cat, id_user))
        conn.commit()
        print("Catégorie supprimée ! (les tâches liées passent à 'sans catégorie')")
    except Exception as e:
        print(f"Erreur : {e}")
    finally:
        if cursor: cursor.close()
        if conn: fermer_connexion(conn)
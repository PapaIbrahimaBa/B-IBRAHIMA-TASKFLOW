from connexion import obtenir_connexion, fermer_connexion

def enregistrer_changement(id_tache, ancien_statut, nouveau_statut, commentaire=None):
    conn = None
    cursor = None
    try:
        conn = obtenir_connexion()
        cursor = conn.cursor()
        sql = """INSERT INTO HISTORIQUE (id_tache, ancien_statut, nouveau_statut, commentaire)
                 VALUES (%s, %s, %s, %s)"""
        cursor.execute(sql, (id_tache, ancien_statut, nouveau_statut, commentaire))
        conn.commit()
    except Exception as e:
        print(f"Erreur historique : {e}")
    finally:
        if cursor: cursor.close()
        if conn: fermer_connexion(conn)

def voir_historique(id_tache):
    conn = None
    cursor = None
    try:
        conn = obtenir_connexion()
        cursor = conn.cursor(dictionary=True)
        sql = """SELECT ancien_statut, nouveau_statut, date_changement, commentaire
                 FROM HISTORIQUE WHERE id_tache = %s
                 ORDER BY date_changement ASC"""
        cursor.execute(sql, (id_tache,))
        lignes = cursor.fetchall()
        if not lignes:
            print("Aucun historique pour cette tâche.")
            return
        print(f"\n--- Historique tâche #{id_tache} ---")
        for h in lignes:
            print(f"  {h['date_changement']} : {h['ancien_statut']} → {h['nouveau_statut']}")
            if h['commentaire']:
                print(f"    Note : {h['commentaire']}")
    except Exception as e:
        print(f"Erreur : {e}")
    finally:
        if cursor: cursor.close()
        if conn: fermer_connexion(conn)
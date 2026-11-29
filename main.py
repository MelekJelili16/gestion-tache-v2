taches = []


def afficher_taches():
    if not taches:
        print("\nAucune tâche enregistrée.")
        return
    print("\n--- Liste des tâches ---")
    for i, tache in enumerate(taches, start=1):
        statut = "Terminée" if tache["terminee"] else "À faire"
        print(f"{i}. [{statut}] {tache['titre']}")


def ajouter_tache():
    titre = input("Entrez le nom de la tâche : ").strip()
    if titre:
        taches.append({"titre": titre, "terminee": False})
        print("Tâche ajoutée avec succès.")
    else:
        print("Le titre ne peut pas être vide.")


def rechercher_tache():
    mot_cle = input("Entrez un mot-clé à rechercher : ").strip().lower()
    resultats = [
        (i, t) for i, t in enumerate(taches, start=1)
        if mot_cle in t["titre"].lower()
    ]
    if not resultats:
        print("Aucune tâche correspondante.")
    else:
        for i, t in resultats:
            statut = "Terminée" if t["terminee"] else "À faire"
            print(f"{i}. [{statut}] {t['titre']}")


def demander_numero_tache(action):
    if not taches:
        print("\nLa liste des tâches est vide.")
        return None
    afficher_taches()
    try:
        num = int(input(f"\nEntrez le numéro de la tâche à {action} : "))
        if 1 <= num <= len(taches):
            return num - 1
        print("Erreur : numéro de tâche inexistant.")
    except ValueError:
        print("Erreur : veuillez entrer un nombre valide.")
    return None


def modifier_tache():
    index = demander_numero_tache("modifier")
    if index is not None:
        nouveau_titre = input("Entrez le nouveau titre de la tâche : ").strip()
        if nouveau_titre:
            taches[index]["titre"] = nouveau_titre
            print("Tâche modifiée avec succès.")
        else:
            print("Modification annulée : le titre ne peut pas être vide.")


def supprimer_tache():
    index = demander_numero_tache("supprimer")
    if index is not None:
        confirmation = input(
            f"Voulez-vous vraiment supprimer '{taches[index]['titre']}' ? (o/n) : "
        ).strip().lower()
        if confirmation in ("o", "oui"):
            taches.pop(index)
            print("Tâche supprimée avec succès.")
        else:
            print("Suppression annulée.")


def marquer_terminee():
    index = demander_numero_tache("marquer comme terminée")
    if index is not None:
        taches[index]["terminee"] = True
        print("Tâche marquée comme terminée.")


def menu():
    while True:
        print("\n=== GESTIONNAIRE DE TÂCHES V2 ===")
        print("1. Ajouter une tâche")
        print("2. Afficher les tâches")
        print("3. Rechercher une tâche")
        print("4. Modifier une tâche")
        print("5. Supprimer une tâche")
        print("6. Marquer une tâche comme terminée")
        print("7. Quitter")

        choix = input("Votre choix (1-7) : ").strip()

        if choix == "1":
            ajouter_tache()
        elif choix == "2":
            afficher_taches()
        elif choix == "3":
            rechercher_tache()
        elif choix == "4":
            modifier_tache()
        elif choix == "5":
            supprimer_tache()
        elif choix == "6":
            marquer_terminee()
        elif choix == "7":
            print("Au revoir !")
            break
        else:
            print("Choix invalide, veuillez réessayer.")


if _name_ == "_main_":
    menu()

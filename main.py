def afficher_menu():
    print("\n*** GESTION DES TÂCHES (V2) ***")
    print("1. Ajouter une tâche")
    print("2. Afficher")
    print("3. Rechercher")
    print("4. Modifier une tâche")
    print("5. Supprimer une tâche")
    print("6. Marquer comme terminée")
    print("0. Quitter")


def demander_numero(liste_taches):
    if len(liste_taches) == 0:
        print("La liste des tâches est vide.")
        return None

    saisie = input("Numéro de la tâche : ").strip()
    if not saisie.isdigit():
        print("Erreur : veuillez entrer un numéro valide.")
        return None

    index = int(saisie) - 1
    if index < 0 or index >= len(liste_taches):
        print("Erreur : ce numéro de tâche n'existe pas.")
        return None

    return index


def ajouter_tache(liste_taches):
    titre = input("Titre de la tâche : ").strip()
    if titre == "":
        print("Erreur : le titre de la tâche ne peut pas être vide.")
    else:
        liste_taches.append({"titre": titre, "terminee": False})
        print("Tâche ajoutée avec succès.")


def afficher_taches(liste_taches):
    if len(liste_taches) == 0:
        print("Aucune tâche enregistrée pour le moment.")
    else:
        print("\n*** Liste des tâches ***")
        for i in range(len(liste_taches)):
            etat = "Terminée" if liste_taches[i]["terminee"] else "À faire"
            print(f"{i + 1}. [{etat}] {liste_taches[i]['titre']}")


def rechercher_tache(liste_taches):
    if len(liste_taches) == 0:
        print("La liste est vide, impossible de rechercher.")
        return

    mot_cle = input("Entrez un mot-clé à rechercher : ").strip().lower()
    if mot_cle == "":
        print("Erreur : veuillez saisir un mot-clé valide.")
        return

    trouve = False
    print(f"\n *** Résultats pour '{mot_cle}' ***")
    for i in range(len(liste_taches)):
        titre_tache = liste_taches[i]["titre"]
        if mot_cle in titre_tache.lower():
            etat = "Terminée" if liste_taches[i]["terminee"] else "À faire"
            print(f"{i + 1}. [{etat}] {titre_tache}")
            trouve = True

    if not trouve:
        print("Aucune tâche ne correspond à votre recherche.")


def modifier_tache(liste_taches):
    afficher_taches(liste_taches)
    index = demander_numero(liste_taches)
    if index is None:
        return

    nouveau_titre = input("Nouveau titre de la tâche : ").strip()
    if nouveau_titre == "":
        print("Erreur : le titre ne peut pas être vide.")
        return

    liste_taches[index]["titre"] = nouveau_titre
    print("Tâche modifiée avec succès.")


def supprimer_tache(liste_taches):
    afficher_taches(liste_taches)
    index = demander_numero(liste_taches)
    if index is None:
        return

    titre_actuel = liste_taches[index]["titre"]
    confirmation = input(f"Confirmer la suppression de '{titre_actuel}' ? (o/n) : ").strip().lower()
    if confirmation == "o":
        liste_taches.pop(index)
        print("Tâche supprimée avec succès.")
    else:
        print("Suppression annulée.")


def marquer_terminee(liste_taches):
    afficher_taches(liste_taches)
    index = demander_numero(liste_taches)
    if index is None:
        return

    liste_taches[index]["terminee"] = True
    print("Tâche marquée comme terminée.")


def main():
    taches = []
    continuer = True

    while continuer:
        afficher_menu()
        choix = input("Votre choix : ").strip()

        if choix == "1":
            ajouter_tache(taches)
        elif choix == "2":
            afficher_taches(taches)
        elif choix == "3":
            rechercher_tache(taches)
        elif choix == "4":
            modifier_tache(taches)
        elif choix == "5":
            supprimer_tache(taches)
        elif choix == "6":
            marquer_terminee(taches)
        elif choix == "0":
            print("Fermeture du programme. À bientôt !")
            continuer = False
        else:
            print("Erreur : option invalide. Veuillez choisir 1, 2, 3, 4, 5, 6 ou 0.")


if __name__ == "__main__":
    main()
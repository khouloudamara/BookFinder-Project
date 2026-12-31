import api
import donnees

livres = donnees.charger()


def afficher_livre(livre, numero=None):
    if numero is not None:
        print("\n----- Livre", numero, "-----")

    print("Titre :", livre.get("titre"))
    print("Auteur :", livre.get("auteur"))
    print("Annee :", livre.get("annee"))
    print("ISBN :", livre.get("isbn"))


while True:
    print("\n========== BOOKFINDER ==========")
    print("1. Rechercher un livre en ligne")
    print("2. Afficher les livres sauvegardes")
    print("3. Rechercher dans mon catalogue")
    print("4. Supprimer un livre")
    print("5. Quitter")
    print("================================")

    choix = input("Votre choix : ").strip()

    if choix == "1":
        titre = input("Entrez le titre d'un livre : ").strip()

        if not titre:
            print("Veuillez entrer un titre.")
            continue

        resultats = api.chercher_livre(titre)

        if resultats is None:
            continue
        if len(resultats) == 0:
            print("Aucun livre trouve.")
        else:
            print("\n--- Resultats de recherche ---")
            for i, livre in enumerate(resultats):
                afficher_livre(livre, i + 1)

            choix_livre = input(
                "\nEntrez le numero du livre a sauvegarder (0 pour annuler) : "
            )

            if choix_livre.isdigit():
                numero = int(choix_livre)

                if numero == 0:
                    print("Sauvegarde annulee.")
                elif 1 <= numero <= len(resultats):
                    livre = resultats[numero - 1]
                    identifiant = livre.get("identifiant")
                    existe = False

                    for l in livres:
                        if l.get("identifiant") == identifiant:
                            existe = True
                            break

                    if existe:
                        print("Ce livre est deja sauvegarde.")
                    else:
                        livres.append(livre)
                        donnees.sauvegarder(livres)
                        print("Livre sauvegarde avec succes !")
                else:
                    print("Numero invalide.")
            else:
                print("Veuillez entrer un nombre.")

    elif choix == "2":
        if len(livres) == 0:
            print("Aucun livre sauvegarde.")
        else:
            print("\n--- Votre catalogue de livres ---")
            for i, livre in enumerate(livres):
                afficher_livre(livre, i + 1)

    elif choix == "3":
        titre = input("Entrez le titre a rechercher dans votre catalogue : ").strip()

        if not titre:
            print("Veuillez entrer un titre.")
            continue

        trouves = []
        for livre in livres:
            if titre.lower() in livre.get("titre", "").lower():
                trouves.append(livre)

        if len(trouves) == 0:
            print("Aucun livre trouve dans votre catalogue.")
        else:
            print("\n--- Livres trouves ---")
            for i, livre in enumerate(trouves):
                afficher_livre(livre, i + 1)

    elif choix == "4":
        if len(livres) == 0:
            print("Aucun livre a supprimer.")
        else:
            print("\n--- Livres sauvegardes ---")
            for i, livre in enumerate(livres):
                afficher_livre(livre, i + 1)

            choix_suppression = input(
                "\nEntrez le numero du livre a supprimer (0 pour annuler) : "
            )

            if choix_suppression.isdigit():
                numero = int(choix_suppression)

                if numero == 0:
                    print("Suppression annulee.")
                elif 1 <= numero <= len(livres):
                    livres.pop(numero - 1)
                    donnees.sauvegarder(livres)
                    print("Livre supprime avec succes !")
                else:
                    print("Numero invalide.")
            else:
                print("Veuillez entrer un nombre.")

    elif choix == "5":
        print("Merci d'avoir utilise BookFinder !")
        break

    else:
        print("Choix invalide. Reessayez.")

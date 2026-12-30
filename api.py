import requests

url = "https://openlibrary.org/search.json"


def chercher_livre(titre):
    params = {
        "title": titre,
        "limit": 10,
        "fields": "key,title,author_name,first_publish_year,isbn"
    }

    try:
        reponse = requests.get(url, params=params, timeout=10)
        reponse.raise_for_status()
        data = reponse.json()

    except requests.exceptions.ConnectionError:
        print("  Pas de connexion au reseau.")
        return None
    except requests.exceptions.Timeout:
        print("  Le serveur met trop de temps a repondre.")
        return None
    except requests.exceptions.RequestException:
        print("  Erreur lors de la communication avec l'API.")
        return None
    except ValueError:
        print("  Reponse JSON invalide.")
        return None

    if not data.get("docs"):
        print("  Livre introuvable.")
        return []

    resultats = []
    for v in data["docs"]:
        auteurs = v.get("author_name", [])
        isbn = v.get("isbn", [])

        resultat = {
            "identifiant": v.get("key"),
            "titre": v.get("title"),
            "auteur": auteurs[0] if auteurs else "Inconnu",
            "annee": v.get("first_publish_year"),
            "isbn": isbn[0] if isbn else "Non disponible"
        }
        resultats.append(resultat)

    return resultats


if __name__ == "__main__":
    results = chercher_livre("Harry Potter")
    if results:
        for livre in results:
            print(livre)

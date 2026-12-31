import json

FICHIER = "data.json"


def charger():
    try:
        with open(FICHIER, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("Le fichier de donnees est invalide.")
        return []


def sauvegarder(elements):
    with open(FICHIER, "w", encoding="utf-8") as f:
        json.dump(elements, f, ensure_ascii=False, indent=2)

if __name__ == "__main__":
    livres = [
        {
            "identifiant": "/works/OL82563W",
            "titre": "Harry Potter",
            "auteur": "J. K. Rowling",
            "annee": 1997,
            "isbn": "9722325337"
        }
    ]

    sauvegarder(livres)

    resultat = charger()

    print(resultat)
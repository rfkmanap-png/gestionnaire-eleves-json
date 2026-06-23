import json

try:
    fichier = open("eleve.json", "r")
    etudiants = json.load(fichier)
    fichier.close()
except:
    etudiants = []

while True:
    print("1. Ajouter un élève")
    print("2. Voir les élèves")
    print("3. Rechercher un élève")
    print("4. Moyenne des notes")
    print("5. Supprimer un élève")
    print("6. Quitter")

    choix = int(input("Choisir un numéro: "))

    if choix == 1:
        note = float(input("Choisir une note: "))
        nom = input("choisir un nom: ")

        etudiants.append({"nom": nom, "note": note})
        print("élève ajouté")

    fichier = open("eleve.json", "w")
    json.dump(etudiants, fichier)
    fichier.close()

    if choix == 2:
        for e in etudiants:
            print(e["nom"], e["note"])

    if choix == 3:
        nom = input("Nom de l'élève rechercher: ")
        for e in etudiants:
            if e["nom"] == nom:
                print(e["nom"], e["note"])

    if choix == 4:
        somme = 0
        count = 0
        for e in etudiants:
            somme += e["note"]
            count += 1
        moyenne = somme / count
        print(moyenne)

    if choix == 5:
        sup = input("Elève à supprimer: ")
        for e in etudiants:
            if e["nom"] == sup:
                etudiants.remove(e)

    fichier = open("eleve.json", "w")
    json.dump(etudiants, fichier)
    fichier.close()

    if choix == 6:
        print("Au revoir !")
        break




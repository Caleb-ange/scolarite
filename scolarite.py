noms = {
    'Ange': 10,
    'Junior': 20,
    'Johan': 8,
    'Rebecca': 13,
    'Jeremie': 16,
}

moyenne = 0

print(f"la vue des cles {noms.values()}")

somme_notes = sum(noms.values())
nombre_eleves = len(noms.keys())

#print(f"somme des notes {somme_notes} et nombre total {noms}")
#print(f'La note de Johan est de {noms["Rebecca"]}')

moyenne = somme_notes / nombre_eleves

print(f"moyenne de la classe {noms} est {moyenne}")
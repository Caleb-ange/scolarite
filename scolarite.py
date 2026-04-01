noms = ['Ange', 'Junior', 'Johan', 'Rebecca', 'Jeremie']
notes = [10, 20, 8, 13, 16]

association = dict(zip(noms, notes))

moyenne = 0

somme_notes = sum(notes)
nombre_eleves = len(noms)

print(f"somme des notes {somme_notes} et nombre total {association}")

moyenne = somme_notes / nombre_eleves

print(f"moyenne de la classe {noms} est {moyenne}")
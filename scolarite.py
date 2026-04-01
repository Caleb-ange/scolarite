noms = ['Ange', 'Junior', 'Johan', 'Rebecca', 'Jeremie']
notes = [10, 20, 8, 13, 16]
somme_notes = 0
nombre_eleves = 0
moyenne = 0

for note in notes:
    somme_notes = somme_notes + note

for nom in noms:
    nombre_eleves = nombre_eleves + 1

print(f"somme des notes {somme_notes} et nombre total {nombre_eleves}")

moyenne = somme_notes / nombre_eleves

print(f"moyenne de la classe {noms} est {moyenne}")
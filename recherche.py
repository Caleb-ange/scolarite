noms = {
    'Ange': 10,
    'Junior': 20,
    'Jules': 20,
    'Johan': 8,
    'Rebecca': 13,
    'Jeremie': 16,
}

valeur = 20

print(noms.items())
#
#for cle, val in noms.items():
#    if val == valeur:
#        print(cle)

print(list(cle for cle, val in noms.items() if val == valeur).pop(0))
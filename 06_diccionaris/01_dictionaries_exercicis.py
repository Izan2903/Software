###
# EXERCICIS (diccionaris)
###

print("\nExercici 1: Crear un diccionari")
# Crea un diccionari anomenat estudiant amb les claus "nom", "edat" i "assignatures"
# (aquesta última, una llista amb tres assignatures). Imprimeix-lo.

estudiant = {
    "nom": "Izan Delgado Rodríguez",
    "edat": 19,
    "assignatures": ["FES", "Xarxes I", "SiSD"]
}

print(estudiant)

print("\nExercici 2: Accedir i modificar")
# Imprimeix la segona assignatura de l'estudiant i canvia'n l'edat a un valor nou.

print(estudiant["assignatures"][1])

estudiant["edat"] = 67
print(estudiant["edat"])

print("\nExercici 3: Afegir i eliminar")
# Afegeix la clau "grau" a l'estudiant i elimina després la clau "edat" amb del.

estudiant["grau"] = "Enginyeria Electrónica de Telecomunicacions"

del estudiant["edat"]

print(estudiant)

print("\nExercici 4: Comprovar claus")
# Comprova amb in si existeixen les claus "nom" i "email" i imprimeix el resultat.

print("nom" in estudiant)
print("email" in estudiant)

print("\nExercici 5: Recórrer un diccionari")
# Recorre el diccionari amb un bucle for i items() i imprimeix cada parella com "clau: valor".

for clau, valor in estudiant.items():
    print(f"{clau}: {valor}")

print("\nExercici 6: Comptar paraules")
# Donada la llista de paraules:
# paraules = ["sol", "lluna", "sol", "estrella", "lluna", "sol"]
# Crea un diccionari que indiqui quantes vegades apareix cada paraula.

paraules = ["sol", "lluna", "sol", "estrella", "lluna", "sol"]

diccionari = {}

for c in paraules:
    if c in diccionari:
        diccionari[c] += 1
    else:
        diccionari[c] = 1

print(diccionari)

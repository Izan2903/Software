print("\n📝 Exercicis sobre tuples")

print("\n1️⃣ Crea una tupla amb els noms de 5 ciutats i mostra la segona i la penúltima ciutat.")

tupla = ("Hospitalet de Llobregat", "Esplugues de Llobregat", "Sant Boi de Llobregat", "Sant Cugat del Vallés", "Vic")

print("Segona ciutat:", tupla[1])
print("Penúltima ciutat:", tupla[-2])

print("\n2️⃣ Donada una tupla amb números enters, compta quantes vegades apareix el número 3 a la tupla.")

tupla = (1, 3, 4, 7, 9, 3, 4, 2, 1, 7, 3, 3, 6, 8, 9, 0, 0, 3, 3, 4, 6, 3)

print("Número de vegades que apareix el número 3:", tupla.count(3))

print("\n3️⃣ Crea una funció que rebi una tupla amb números i retorni una tupla nova amb els números ordenats de menor a major.")

def ordenar_tupla(tupla):
    llista = list(tupla)
    llista.sort()
    tupla = tuple(llista)

    return tupla

tupla = (9, 2, 6, 7, 3, 9, 0 , 1, 3, 2, 8)

print(ordenar_tupla(tupla))
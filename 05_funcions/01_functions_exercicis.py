###
# EXERCICIS (funcions)
###

print("\nExercici 1: Funció de salutació")
# Crea una funció saludar_a(nom, salutacio="Hola") que imprimeixi la salutació seguida del nom.
# Prova-la amb i sense el segon argument.

def saludar_a(nom, salutacio="Hola"):
    print(f"{salutacio} {nom}")

saludar_a("Izan")
saludar_a("Izan", "Get out")

print("\nExercici 2: Parell o senar")
# Crea una funció es_parell(numero) que retorni True si el número és parell i False si no ho és.

def es_parell(numero):
    if numero % 2 == 0:
        print("True")
    else:
        print("False")

es_parell(4)
es_parell(7)

print("\nExercici 3: Mitjana d'una llista")
# Crea una funció mitjana(numeros) que rebi una llista de números i en retorni la mitjana.
# Fes servir un bucle for.

def mitjana(numeros):
    suma = 0
    for c in numeros:
        suma += c
    return suma/len(numeros)

print(mitjana([10, 20, 30, 40, 50, 60]))

print("\nExercici 4: Suma amb *args")
# Crea una funció sumar_tot(*args) que retorni la suma de tots els números rebuts.
# Prova-la amb 2, 5 i 10 arguments.

def sumar_tot(*args):
    suma = 0
    for c in args:
        suma += c
    return suma

print(sumar_tot(1, 2))
print(sumar_tot(1, 2, 3, 4, 5))
print(sumar_tot(1, 2, 3, 4, 5, 6, 7, 8, 9, 10))

print("\nExercici 5: Taula de multiplicar")
# Crea una funció taula_multiplicar(numero, limit=10) que imprimeixi la taula de multiplicar
# del número fins al límit indicat, fent servir range().

def taula_multiplicar(numero, limit=10):
    for c in range(1, limit + 1):
        print(f"{numero} x {c}")

taula_multiplicar(5)

print("\nExercici 6: Informació amb **kwargs")
# Crea una funció mostrar_perfil(**kwargs) que imprimeixi cada parella clau: valor.
# Crida-la amb les dades d'un estudiant (nom, edat, grau).

def mostrar_perfil(**kwargs):
    for clau, valor in kwargs.items():
        print(f"{clau}: {valor}")

mostrar_perfil(Nom="Izan", Edat=19, Grau="Enginyeria Electrònica de Telecomunicacions")

print("\nExercici 7: Reconvertir exercicis anteriors")
# Torna a l'exercici del factorial (while) i del màxim d'una llista (for)
# i converteix-los en funcions que retornin el resultat.

def factorial(num):
    fact = 1
    while num >= 1:
        fact = num*fact
        num -= 1
    return fact

print(f"El factorial es {factorial(4)}")

def maxim_llista(llista):
    max = llista[0]

    for c in llista:
        if c >= max:
            max = c
    return max

print(f"El maxim de la llista es el {maxim_llista([33, 5, 20, 4, 45, 67, 23])}")

print("\nExercici 8: Comptar vocals")
# Crea una funció comptar_vocals(text) que rebi una cadena de text i retorni quantes vocals
# (a, e, i, o, u) conté. Ha de funcionar tant amb majúscules com amb minúscules.

def comptar_vocals(text):

    vocals = "aàáeèéiìíoóòuúùAÁÀEÉÈIÍÌOÓÒUÚÙ"

    comptador = 0

    for c in text:
        if c in vocals:
            comptador += 1

    print(f"Hi han al text {comptador} vocals")

comptar_vocals("We love you so much")

print("\nExercici 9: Retorn múltiple (mínim i màxim)")
# Crea una funció minim_i_maxim(numeros) que rebi una llista de números i retorni tant el valor
# mínim com el valor màxim alhora. Desempaqueta el resultat en dues variables.

def minim_i_maxim(numeros):
    max = numeros[0]
    min = numeros[0]

    for c in numeros:
        if c >= max:
            max = c

        elif c <= min:
            min = c

    return min, max

min, max = minim_i_maxim([56, 45, 60, 67, 39, 40, 33])

print(f"El número mínim de la llista es el {min} y el màxim es el {max}")

print("\nExercici 10: Palíndrom")
# Crea una funció es_palindrom(text) que retorni True si una paraula es llegeix igual d'esquerra a dreta
# que de dreta a esquerra (ignorant majúscules i minúscules), i False en cas contrari.

def es_palindrom(text):

    texto = text.lower()
    inversa = ""

    for c in texto:
        inversa = c + inversa

    if inversa == texto:
        return True
    else:
        return False

print(es_palindrom("Elsa"))
print(es_palindrom("Ana"))
###
print("EXERCICIS - Fitxers TXT")
# Treballa amb rutes rebudes per paràmetre i encoding="utf-8".
# Fes les proves dins de TemporaryDirectory per conservar les dades existents.
###

from pathlib import Path
from tempfile import TemporaryDirectory

# Exercici 1 - Bàsic - Desar un missatge

def desar_missatge(ruta, missatge):

    with open(ruta, "w", encoding = "utf-8") as fitxer:
        fitxer.write(missatge)

def llegir_missatge(ruta):

    with open(ruta, "r", encoding="utf-8") as fitxer:
        return fitxer.read()

# Exercici 2 - Bàsic - Comptar lectures

def comptar_lectures(ruta):

    comptador = 0

    with open(ruta, "r", encoding="utf-8") as fitxer:

        for c in fitxer:
            
            text = c.strip()

            if text != "":
                comptador += 1

    return comptador

# Exercici 3 - Intermedi - Recuperar valors vàlids

def llegir_valides(ruta):

    missatges = []

    with open(ruta, "r", encoding="utf-8") as fitxer:
        for c in fitxer:
            text = c.strip()

            if text != "":
                try:
                    missatges.append(float(text))

                except ValueError:
                    continue

    return missatges

# Exercici 4 - Repte opcional - Registre acumulatiu

def afegir_esdeveniment(ruta, missatge):

    with open(ruta, "a", encoding="utf=8") as fitxer:
        fitxer.write(missatge + "\n")

# Exercici 5 - Intermedi - Filtrar temperatures

def filtrar_temperatures(ruta_origen, ruta_desti, llindar):

    temperatures_bones = []

    temperatura = llegir_valides(ruta_origen)

    for c in temperatura:
        if c >= llindar:
            temperatures_bones.append(c)

    with open(ruta_desti, "w", encoding="utf-8") as fitxer:
        for c in temperatures_bones:
            fitxer.write(f"{c}\n")

# Exercici 6 - Intermedi - Crear un resum d'un fitxer

def crear_resum(ruta_origen, ruta_resum):

    num = comptar_lectures(ruta_origen)

    lectures = llegir_valides(ruta_origen)

    with open(ruta_resum, "w", encoding="utf-8") as fitxer:

        fitxer.write(f"Nombre de lectures: {num}\n")

        if lectures:

            max = lectures[0]
            min = lectures[0]
            suma = 0
    
            for c in lectures:
                if c >= max:
                    max = c
                if c <= min:
                    min = c
    
                suma += c
    
            mitjana = suma / num

            fitxer.write(f"Mínima: {min} °C\n")
            fitxer.write(f"Màxima: {max} °C\n")
            fitxer.write(f"Mitjana: {mitjana:.1f} °C\n")
            return

        fitxer.write("No hi ha dades per resumir.\n")

def main():

    with TemporaryDirectory() as carpeta:

        ruta = Path(carpeta) / "prova.txt"

        print("\nExercici 1 - Bàsic - Desar un missatge")
        # Implementa desar_missatge(ruta, missatge) i llegir_missatge(ruta).
        # Escriu tot el missatge amb mode w i recupera'l amb read().
        # Entrada de prova, "Sensor de tensió actiu\n".
        # llegir_missatge ha de retornar el mateix text amb el salt final.
        # Cas límit, el missatge "" es recupera com "".
        missatge_inicial = "Sensor de tensió actiu\n"

        desar_missatge(ruta, missatge_inicial)
        print(repr(llegir_missatge(ruta)))

        desar_missatge(ruta, "")
        print(repr(llegir_missatge(ruta)))

        print("\nExercici 2 - Bàsic - Comptar lectures")
        # Implementa comptar_lectures(ruta). Compta les línies que no queden buides
        # després d'aplicar strip(), sense convertir-les a nombres.
        # Contingut inicial, "20.0\n\n21.5\n   \n". Resultat esperat, 2.
        # Un fitxer buit ha de donar 0. Si falta, propaga FileNotFoundError.
        contingut_registre = "20.0\n\n21.5\n   \n"

        desar_missatge(ruta, contingut_registre)
        print(comptar_lectures(ruta))

        desar_missatge(ruta, "")
        print(comptar_lectures(ruta))
        try:
            comptar_lectures(Path(carpeta) / "noexisteix.txt", )

        except FileNotFoundError:
            print("FileNotFoundError")

        print("\nExercici 3 - Intermedi - Recuperar valors vàlids")
        # Implementa llegir_valides(ruta). Converteix cada línia no buida amb float.
        # Si una línia genera ValueError, ignora-la i continua amb la següent.
        # El contracte d'aquest exercici només inclou decimals finits o text invàlid.
        # Entrada, "20.0\nerror\n\n22.0\n". Sortida, [20.0, 22.0].
        # Cas límit, totes les línies invàlides o buides han de retornar [].
        contingut_amb_error = "20.0\nerror\n\n22.0\n"

        desar_missatge(ruta, contingut_amb_error)
        print(llegir_valides(ruta))

        desar_missatge(ruta, "\nerror\n\n\nerror\n")
        print(llegir_valides(ruta))
        
        print("\nExercici 4 - Repte opcional - Registre acumulatiu")
        # Implementa afegir_esdeveniment(ruta, missatge) amb mode a.
        # Cada crida afegeix el missatge i un salt de línia.
        # Precondició, el missatge rebut no conté salts de línia.
        # Amb un fitxer inicialment absent i les crides amb "Inici" i "Aturada",
        # la lectura completa ha de donar "Inici\nAturada\n".
        # Repetir "Inici" ha d'afegir una tercera línia, conservant les dues anteriors.
        esdeveniments = ["Inici", "Aturada"]

        ruta2 = Path(carpeta) / "esdeveniments.txt"

        afegir_esdeveniment(ruta2, "Inici")
        afegir_esdeveniment(ruta2, "Aturada")
        print(repr(llegir_missatge(ruta2)))

        afegir_esdeveniment(ruta2, "Inici")
        print(repr(llegir_missatge(ruta2)))

        print("\nExercici 5 - Intermedi - Filtrar temperatures")
        # Implementa filtrar_temperatures(ruta_origen, ruta_desti, llindar).
        # Llegeix les temperatures de ruta_origen i desa a ruta_desti només les que
        # siguin iguals o superiors al llindar, una per línia i amb un decimal.
        # Entrada, "18.5\n25.7\n27.3\n20.5\n" i llindar 25.0.
        # La lectura del fitxer de destí ha de donar [25.7, 27.3].
        # Si cap temperatura supera el llindar, el fitxer de destí ha d'existir buit.
        temperatures_per_filtrar = "18.5\n25.7\n27.3\n20.5\n"
        llindar_temperatures = 25.0

        temperatures_origen = Path(carpeta) / "temperatures_origen.txt"
        desar_missatge(temperatures_origen, temperatures_per_filtrar)
        temperatures_desti = Path(carpeta) / "temperatures_desti.txt"

        filtrar_temperatures(temperatures_origen, temperatures_desti, llindar_temperatures)
        print(llegir_missatge(temperatures_desti))
        print(llegir_valides(temperatures_desti))

        desar_missatge(temperatures_origen, "24.9\n15.2\n6.7\n3.3\n17.5\n")
        filtrar_temperatures(temperatures_origen, temperatures_desti, llindar_temperatures)
        print(llegir_missatge(temperatures_desti))
        print(llegir_valides(temperatures_desti))

        print("\nExercici 6 - Intermedi - Crear un resum d'un fitxer")
        # Implementa crear_resum(ruta_origen, ruta_resum).
        # Llegeix temperatures i escriu un resum amb aquest format exacte:
        # "Nombre de lectures: 4\nMínima: 18.5 °C\nMàxima: 27.3 °C\nMitjana: 23.0 °C\n"
        # Entrada, "18.5\n25.7\n27.3\n20.5\n". Arrodoneix la mitjana a un decimal.
        # El fitxer buit ha de produir només:
        # "Nombre de lectures: 0\nNo hi ha dades per resumir.\n"

        ruta_origen = Path(carpeta) / "origen.txt"
        desar_missatge(ruta_origen, "18.5\n25.7\n27.3\n20.5\n")
        ruta_desti = Path(carpeta) / "desti.txt"

        crear_resum(ruta_origen, ruta_desti)
        print(llegir_missatge(ruta_desti))
        print(repr(llegir_missatge(ruta_desti)))

        desar_missatge(ruta_origen, "")

        crear_resum(ruta_origen, ruta_desti)
        print(llegir_missatge(ruta_desti))
        print(repr(llegir_missatge(ruta_desti)))


if __name__ == "__main__":
    main()
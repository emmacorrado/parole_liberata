"""
PUNTO 3: Le parole chiave
F) Estrazione delle dieci parole con il TF-IDF più alto per ogni canto
   e salvataggio in un DataFrame (una riga per canto).
G) Confronto delle parole chiave con il contenuto di quattro canti (II, XII, XIII, XVI)
"""

import pandas as pd
# Importa direttamente i risultati sui 20 canti già calcolati in punto2.py
from punto2 import df, posizione, tfidf, vocabolario



# --- PUNTO 3F: Definizione di una funzione che ricavi le 10 parole con il TF-IDF più alto ---

def prime_parole_canto(tfidf, vocabolario, indice_riga, n_parole=10):
    """Restituisce la lista (prime_parole) delle n_parole con TF-IDF più alto per un singolo canto"""
    
    # Crea un dizionario che conterrà le coppie {parola: tfidf} del canto
    punteggi = {}
    # Per ogni colonna che assume il valore j nel range di len_vocabolario (0, 1, ..., 12266)
    for j in range(len(vocabolario)):
        # Recupera la parola corrispondente all'indice di colonna j
        parola = vocabolario[j]
        # Salva nel dizionario il valore TF-IDF di parola (letto alla riga indice_riga e colonna j)
        punteggi[parola] = tfidf[indice_riga, j]
        # ES. risultato: creazione di un dizionario (punteggi) che associa ogni parola al suo valore TF-IDF nel canto i
            # Giro i=0 (Canto 1): punteggi = {parola1 : TF-IDF1, parola2 : TF-IDF2, ... parola12267: TF-IDF12267}
            # Giro i=1 (Canto 2): punteggi = {riempito con i valori del canto 2 come sopra}
            # ...e così via fino al canto 20 (i=19)

    # Ordina le parole dal valore TF-IDF più alto al più basso (reverse=True)
    parole_ordinate = sorted(punteggi, key=punteggi.get, reverse=True)

    # Restituisce solo le prime n_parole (di default le prime 10)
    prime_parole = parole_ordinate[:n_parole]

    return prime_parole
    # ES. Per il canto 1: prime_parole = ["messi", "tortosa", "grecia", "anno", "cinquemila", "fate", "gabriel", "impazienti", "luoghi", "quattrocento"]



# --- PUNTO 3F: Costruzione del DataFrame delle 10 parole chiave per ognuno dei 20 canti ---

# Lista vuota che conterrà un dizionario delle 10 parole con TF_IDF più alto (= una riga) per ciascuno dei 20 canti
righe = []

# Scorre gli indici di riga della matrice tfidf (tfidf.shape[0] = 20 canti, indici 0..19)
    # - tfidf.shape restituisce la tupla (20, 12267) --> accedendo agli elementi della tupla con gli indici nelle quadre ottieni:
    # - tfidf.shape[0] → il primo elemento, cioè 20 (n° di righe della matrice = i 20 canti).
    # - tfidf.shape[1] → il secondo elemento, cioè 12267 (n° di colonne della matrice = le parole uniche del vocabolario)
for i in range(tfidf.shape[0]):
    # Trova le 10 parole con TF-IDF più alto per il canto corrente
    prime_parole = prime_parole_canto(tfidf, vocabolario, i, n_parole=10)
        # Restituisce:
        # prime_parole di canto 1 = ["messi", "tortosa", "grecia", "anno", "cinquemila", "fate", "gabriel", "impazienti", "luoghi", "quattrocento"]
        # prime_parole di canto 2 = ["alete", "rogo", "furto", "olindo", "sofronia", "sola", "speri", "potranno", "unito", "vengo"]
        # ecc. per tutti i 20 canti

    # Costruisce il dizionario della riga per ogni canto (i + 1 perché i canti partono da 1)
    riga_canto = {"canto": i + 1}      # il dizionario contiene, per ora, una sola coppia chiave : valore
    # Scorre le posizioni della lista prime_parole (k+1 assume i valori da 1 a 10)
    for k in range(len(prime_parole)):
        # Costruisce il nome della colonna (parola_1, parola_2... fino a parola_10)
        nome_colonna = f"parola_{k + 1}"
        # Aggiunge al dizionario riga_canto le nuove coppie chiave: valore --> ES:
            # parola_1 : "alete" (prime_parole[0])
            # parola_2 : "rogo" (prime_parole[1])
        riga_canto[nome_colonna] = prime_parole[k]

    # Aggiunge il dizionario riga_canto in fondo alla lista righe
    righe.append(riga_canto)

# ES. Risultato contenuto in righe[] --> una lista di 20 dizionari:
# [ {"canto": 1, "parola_1": "messi", "parola_2": "tortosa", ..., "parola_10": "quattrocento"},
#   {"canto": 2, "parola_1": "alete", "parola_2": "rogo",    ..., "parola_10": "vengo"}, ... fino a canto 20 ]

 # Trasforma la lista di 20 dizionari in un DataFrame pandas (20 righe x 11 colonne), in cui per ogni dizionario:
    # - le chiavi (canto, parola_1 ecc) diventano i nomi delle colonne
    # - i valori (messi, tortosa ecc) diventano le righe
df_parole_chiave = pd.DataFrame(righe)
print("\n\nPUNTO 3F) Le 10 parole chiave (TF-IDF) per ciascuno dei 20 canti:")
# Stampa l'intera tabella senza tagliare righe/colonne (.to_string) e nascondendo gli indici 0..19 (index=False)
print(df_parole_chiave.to_string(index=False))



# --- PUNTO 3G: Parole chiave e df per i canti II, XII, XIII e XVI ---
print("\n\nPUNTO 3G) Parole chiave e df per i canti II, XII, XIII e XVI:")

# Scorre i 4 canti scelti per il confronto con la trama
for numero_canto in [2, 12, 13, 16]:
    # Recupera il dizionario già pronto nella lista righe (indice - 1 perché si parte da 0)
    riga = righe[numero_canto - 1]
    print(f"\nCanto {numero_canto}:")

    # Scorre le 10 colonne parola_1 ... parola_10 del canto corrente
    for k in range(1, 11):
        parola = riga[f"parola_{k}"]
        # Usa il dizionario posizione per trovare l'indice di colonna j della parola
        j = posizione[parola]
        # Stampa la parola e in quanti canti compare almeno una volta (df)
        print(f"  {parola} (df = {int(df[j])})")


""" 
RISPOSTA AL PUNTO 3G:
Guardando solo il nome della parola nella tabella del Punto 3f, non puoi sapere se è finita in top 10 perché 
è davvero frequentissima in quel canto (tf alto) oppure solo perché compare in un unico canto (df basso = 1) 
e l'idf le ha dato il peso massimo (più df è piccolo, più la parola riceve un "bonus" alto).

Con df stampato accanto alla parola, hai in mano la prova:
 A) df = 1 su un nome proprio o una parola centrale della trama
    Queste parole esistono solo nel Canto II e in nessun altro canto del poema e per questo hanno idf massimo
    Qui il TF-IDF funziona bene perché centra subito i protagonisti e l'oggetto chiave del canto.

B) df = 1 o 2 su una parola banale o un verbo qualunque (ma con forma diversa dal solito)
    Parole come "potranno" o "speri" non riassumono la storia di Olindo e Sofronia.
    Eppure entrano nella top 10 perché, per pura coincidenza, Tasso ha usato quella forma particolare della parola solo in quel canto
    E' la prova numerica del fallimento del metodo sulle parole rare "per caso" e non davvero tematiche.

C) df alto (es. df = 8) che riesce comunque a entrare in top 10
    Alcune parole compaiono in molti canti e hanno quindi un idf basso.
    Ma se proprio quelle parole vengono ripetute, per caso, tantissime volte dentro un certo canto
    avranno un tf molto grande e quindi un tf-idf comunque molto alto.
    Qui quindi è il picco di ripetizioni dentro quel singolo canto a far fallire il metodo.
"""
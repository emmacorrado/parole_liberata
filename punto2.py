"""
PUNTO 2: Il TF-IDF fatto a mano
D) Costruzione a mano con NumPy della matrice documenti-termini, tf, df, idf e TF-IDF
   sui 20 canti della Gerusalemme liberata e verifica delle forme (shape) degli array.
E) Verifica del codice su un esempio piccolo (tre ottave trattate come documenti)
   con confronto rispetto al calcolo manuale.
"""

import numpy as np
from punto1 import estrai_parole, leggi_canto


# --- PUNTO 2D: Creazione funzioni per vocabolario, matrice, TF-IDF ---

def costruisci_vocabolario(documenti):
    """Restituisce la lista ordinata delle parole uniche in ordine alfabetico e il dizionario parola -> indice."""
    # Crea un insieme (set) vuoto per raccogliere tutte le parole senza duplicati
    parole_uniche = set()
    # Scorre ogni documento (lista di parole) nella lista documenti
    for doc in documenti:
        # Scorre ogni singola parola del documento corrente
        for parola in doc:
            # Aggiunge la parola all'insieme (se è già presente viene ignorata)
            parole_uniche.add(parola)
    # Trasforma l'insieme in una lista ordinata alfabeticamente
    vocabolario = sorted(parole_uniche)

    # Crea un dizionario inverso vuoto che assocerà ogni parola al suo indice di colonna {parola1 : j1, parola2 : j2, ecc}
    posizione = {}
    # Scorre vocabolario ottenendo sia l'indice numerico j (0, 1, 2, ...) sia la parola
    for j, parola in enumerate(vocabolario):
        # Salva nel dizionario la coppia {chiave = parola : valore = indice di colonna j}
        posizione[parola] = j

    # Restituisce sia la lista ordinata sia il dizionario inverso
    return vocabolario, posizione


def calcola_tfidf(documenti):
    """Costruisce la matrice e calcola conteggi, tf, df, idf e tfidf a partire da una lista di documenti tokenizzati."""
    # Ottiene il vocabolario ordinato e il dizionario inverso {parola : indice di colonna}
    vocabolario, posizione = costruisci_vocabolario(documenti)
    # Numero totale di documenti (--> poi: righe della matrice = 20 canti)
    n_documenti = len(documenti)
    # Numero totale di parole uniche nel vocabolario (--> poi colonne della matrice)
    n_parole = len(vocabolario)

    # COSTRUZIONE MATRICE
    # Matrice (conteggi): crea un array NumPy pieno di 0, di dimensione (n° di documenti e n° di parole)
    conteggi = np.zeros((n_documenti, n_parole))  
    # Scorre ogni documento insieme al suo indice di riga i (0 = canto 1, 1 = canto 2, 2 = canto3 ...)
    for i, doc in enumerate(documenti):
        # Per ogni parola del documento corrente (= di ogni canto)
        for parola in doc:
            # Nella matrice conteggi, all'incrocio fra i (riga = n° canto) e posizione[parola] (=colonna), aggiungi +1
            # (es: se nel canto1 leggi "selva" nella matrice all'incrocio tra selva e canto1 aggiungi +1)
            conteggi[i, posizione[parola]] += 1

    # CALCOLO TF-IDF
    # axis=1 somma, per ogni riga, i valori lungo le colonne = calcolando il n° totale di parole di ciascun canto
    # keepdims=True mantiene la forma a colonna (n_documenti, 1) per permettere la divisione successiva
    lunghezze = conteggi.sum(axis=1, keepdims=True)
   
    # Term Frequency (TF): divide i conteggi di ogni canto per la sua lunghezza (frequenza relativa: TF)
    tf = conteggi / lunghezze
   
    # Document Frequency (DF): conta in quanti canti compare ogni parola almeno una volta (es. armi compare in 3 canti)
    # - (conteggi > 0) crea una matrice di True e False, trasformando i numeri in True (1) / False (0)
    # - axis=0 somma, per ogni colonna, i valori (True(1) / False(0)) scorrendo le righe
    df = (conteggi > 0).sum(axis=0) #df = vettore in cui per ogni parola del vocabolario ordinato mi dice in quanti canti compare
   
    # Inverse Document Frequency (IDF): calcola il peso di rarità di ogni parola con il logaritmo in base 10
    idf = np.log10(n_documenti / df)
   
    # TFIDF: moltiplica ogni colonna di TF per il corrispondente valore IDF (broadcasting)
    tfidf = tf * idf

    return vocabolario, posizione, conteggi, tf, df, idf, tfidf



# --- PUNTO 2D: Calcolo del TF-IDF sui 20 canti della Gerusalemme liberata ---

# Lista vuota che conterrà una lista di parole per ciascuno dei 20 canti
documenti_canti = []
# Scorre i canti da 1 a 20 (range esclude il 21)
for canto in range(1, 21):
    # Legge il canto in minuscolo e con gli accenti normalizzati
    testo_canto = leggi_canto(canto, normalizza=True)   #stringa
    # Divide il testo nelle sue parole con estrai_parole
    parole = estrai_parole(testo_canto)                 #lista di stringhe
    # Aggiunge la lista delle parole del canto a documenti_canti
    documenti_canti.append(parole)                      #lista di liste di stringhe
    # Contenuto documenti_canti:
    #[   ["canto", "l", "arme", "pietose", "e", "l", "capitano"],              # Canto 1 (7 parole)
    #    ["mentre", "il", "tiranno", "s", "apparecchia", "a", "l", "armi"],    # Canto 2 (8 parole)
    #    ["già", "l", "aura", "messaggera", "erasi", "desta"],                 # Canto 3 (6 parole)
    #    [ecc. fino a canto 20]   ]

# Chiama la funzione calcola_tfidf sui 20 canti e salva i 7 risultati in variabili distinte
vocabolario, posizione, conteggi, tf, df, idf, tfidf = calcola_tfidf(documenti_canti)

# Stampa le dimensioni (righe, colonne) di ciascun array NumPy
print("\n\nPUNTO 2D) Forme (shape) degli array sui 20 canti:")
# shape restituisce le dimensioni dell'array: (righe, colonne) se è una tabella (2D), oppure (lunghezza,) se è una fila di numeri (1D)
print(f"conteggi : {conteggi.shape}")
print(f"tf       : {tf.shape}")
print(f"df       : {df.shape}")
print(f"idf      : {idf.shape}")
print(f"tfidf    : {tfidf.shape}")



# --- PUNTO 2E: Verifica su tre ottave del Canto I (trattate come tre documenti) ---

# TRE OTTAVE A SCELTA (canto I, prime 3 ottave)
# Legge il testo del Canto I in minuscolo e con gli accenti normalizzati
testo_canto_1 = leggi_canto(1, normalizza=True)

# Sul testo Canto I: toglie gli spazi/a capo, divide per riga vuota ("\n\n") = in ottave, prende i primi 3 elementi (prime 3 ottave)
ottave_canto_1 = testo_canto_1.strip().split("\n\n")[:3]

# Trasforma ciascuna delle 3 ottave del Canto I in una lista di parole (ottenendo una lista di 3 liste)
documenti_ottave = []
for ottava in ottave_canto_1:               # per ogni ottava in ottave_canto_1 (che contiene le prime 3 ottave)
    parole_ottava = estrai_parole(ottava)   # crea una lista delle sue parole (con estrai_parole)
    documenti_ottave.append(parole_ottava)  # e aggiungi ogni lista a documenti_ottave --> che sarà quindi una lista di 3 liste di parole

# Calcola vocabolario, indici e matrici TF-IDF sulle 3 ottave
voc_ott, pos_ott, cont_ott, tf_ott, df_ott, idf_ott, tfidf_ott = calcola_tfidf(documenti_ottave)

print("\n\nPUNTO 2E) Verifica del codice sulle prime 3 ottave del Canto I:")
# Stampa numero, numero di parole e lista di parole di ciascuna ottava
print("\nElenco delle prime 3 ottave: numero ottava, numero di parole e lista di parole:")
for i in range(3):
    # Prende la lista di parole dell'ottava corrente (indice 0, 1 o 2)
    doc = documenti_ottave[i]
    # Stampa numero ottava (partendo da 1), n° totale parole e la lista di parole
    print(f"\nOttava {i + 1} ({len(doc)} parole): {doc}")


# TRE PAROLE DI ESEMPIO (una parola presente in tutte e tre le ottave (df=3), una in due (df=2), una in una sola (df=1)
parola_df3 = ""
parola_df2 = ""
parola_df1 = ""

for p in voc_ott:
    # Usa il dizionario pos_ott per sapere a quale numero di colonna corrisponde la parola p
    colonna = pos_ott[p]       
     # Va nel vettore df_ott alla posizione "colonna" e legge in quante ottave compare quella parola     
    frequenza = df_ott[colonna]

    # 'parola_df3 ==""' controlla se parola_df3 è vuoto, perchè parola_df3 deve salvare solo il primo esempio che troviamo
    if frequenza == 3 and parola_df3 == "":
        parola_df3 = p
    elif frequenza == 2 and parola_df2 == "":
        parola_df2 = p
    elif frequenza == 1 and parola_df1 == "":
        parola_df1 = p


print("\n\nVerifica dei valori TF-IDF delle 3 parole di esempio:")

# Ciclo esterno: scorre una alla volta le tre parole scelte per il controllo manuale
for parola in [parola_df3, parola_df2, parola_df1]:
    # Recupera l'indice di colonna j corrispondente alla parola nel vocabolario
    j = pos_ott[parola]
    # Stampa i valori globali della parola: df e idf arrotondato a 6 decimali (.6f) 
    print(f"\nParola: '{parola}' | df = {df_ott[j]} | idf = {idf_ott[j]:.6f}")
    
    # Ciclo interno (per la parola corrente): gira 3 volte (indici di riga i = 0, 1, 2) per scorrere le tre ottave
    for i in range(3):
        print(
            f"  Ottava {i + 1}: "
            f"tf = {int(cont_ott[i, j])}/{len(documenti_ottave[i])} = {tf_ott[i, j]:.6f} | "
                # int(cont_ott[i, j]) = quante volte la parola j compare nell'ottava i (int(...) lo trasforma in un numero intero)
                # / len(documenti_ottave[i]): numero totale di parole dell'ottava i
            f"tfidf = {tf_ott[i, j]:.6f} * {idf_ott[j]:.6f} = {tfidf_ott[i, j]:.6f}"
        )
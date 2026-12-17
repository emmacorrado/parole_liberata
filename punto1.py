"""
PUNTO 1:  Il corpus, e un problema nascosto
A) Lettura dei 20 canti della Gerusalemme liberata, costruzione del DataFrame riassuntivo
B) Confronto delle parole più frequenti
C) Normalizzazione degli accenti.
"""

from collections import Counter
import re
import pandas as pd

# Tabella di traduzione caratteri: sostituisce accenti acuti e segni diacritici
# anomali con le corrispondenti vocali standard (es. á -> à, í -> ì, ú -> ù)
ACCENTI = str.maketrans("áíúïüëäöñêîôû", "àìùiueaoaeiou")


# --- FUNZIONI DI SUPPORTO: Lettura del canto ed estrazione delle parole ---

def leggi_canto(numero_canto, normalizza=False):
    """Legge il file del canto indicato e restituisce il testo in minuscolo."""
    # Costruisce il percorso con f-string ({:02d} formatta il numero su 2 cifre)
    nome_file = f"poemi/liberata/liberata-{numero_canto:02d}.txt"
    # Apre il file in lettura ("r") con codifica utf-8 (essenziale per le accentate)
    with open(nome_file, "r", encoding="utf-8") as f:
        # .read() legge tutto il testo in un'unica stringa; .lower() uniforma in minuscolo
        testo = f.read().lower()

    # normalizza è un interruttore opzionale (di default False); se True, ripulisce gli accenti
    if normalizza:
        testo = testo.translate(ACCENTI)

    # Restituisce la stringa del canto in minuscolo (ed eventualmente normalizzato)
    return testo


def estrai_parole(testo):
    """Estrae e restituisce la lista delle parole del testo usando re.findall."""
    return re.findall(r"\w+", testo)
    # il pattern \w+ cattura soltanto sequenze consecutive di caratteri di parola,
    # ignorando spazi, punteggiatura e apostrofi, che vengono eliminati e trattati come separatori tra le parole.



# --- PUNTO 1A: Costruzione del DataFrame del corpus ---

# Lista vuota che raccoglierà 20 dizionari, per ciascuno dei 20 canti
righe = []

# Scorre i canti da 1 a 20 (range si ferma prima del 21)
for canto in range(1, 21):
    # Chiama la funzione leggi_canto per ottenere il testo (la stringa del canto in minuscolo) del canto corrente
    testo = leggi_canto(canto, normalizza=False)
    # Isola le ottave: .split("\n\n") taglia dove trova una riga vuota (=fine ottava), .strip() toglie spazi/a capo in eccesso a inizio e fine file
    ottave = testo.strip().split("\n\n")
    # Chiama la funzione estrai_parole per ottenere la lista di tutte le parole del canto (comprese le ripetizioni)
    parole = estrai_parole(testo)
    # Trasforma la lista "parole" in un insieme (set) per eliminare le ripetizioni
    parole_diverse = set(parole)

    # Aggiunge in fondo alla lista 'righe' un dizionario con i 4 dati del canto corrente (20 canti = 20 dizionari)
    righe.append({
        "canto": canto,
        "ottave": len(ottave),
        "parole": len(parole),
        "parole_diverse": len(parole_diverse),
    })

# Trasforma la lista di 20 dizionari in una tabella Pandas (DataFrame):
# le chiavi dei dizionari diventano i nomi delle colonne, ogni dizionario una riga
df_corpus = pd.DataFrame(righe)     #df_corpus = DataFrame del corpus
print("\nPUNTO 1A) Riepilogo dei 20 canti della Gerusalemme liberata")
# .to_string(index=False) stampa tutta la tabella senza tagliare righe e nascondendo la colonna degli indici
print(df_corpus.to_string(index=False))



# --- PUNTO 1B: Confronto parole frequenti (Canto I vs Canto V) e problema degli accenti ---

# Chiamate annidate: legge il canto senza normalizzare gli accenti, poi estrae le parole
parole_canto_1 = estrai_parole(leggi_canto(1, normalizza=False))
parole_canto_5 = estrai_parole(leggi_canto(5, normalizza=False))

print("\n\nPUNTO 1B)")
# Counter conta quante volte si ripete ogni parola (creando un dizionario {parola: conteggio})
# .most_common(50) ordina dalla più frequente e restituisce le prime 50 coppie (parola, n)
print("Top 50 parole Canto I")
print(Counter(parole_canto_1).most_common(50))

print("\nTop 50 parole Canto V")
print(Counter(parole_canto_5).most_common(50))

# Verifica esplicita canto per canto delle due grafie 'più' (grave) e 'piú' (acuto)
print("\nConteggio 'più' vs 'piú' canto per canto (prima della normalizzazione)")
righe_accenti = []
for canto in range(1, 21):
    # Conta le occorrenze di tutte le parole nel canto corrente (senza normalizzazione)
    conteggi = Counter(estrai_parole(leggi_canto(canto, normalizza=False)))
    # Aggiunge in fondo alla lista 'righe_accenti' un dizionario con i 3 dati del canto corrente (20 dizionari)
    righe_accenti.append({
        "canto": canto,
        "più (grave)": conteggi["più"],
        "piú (acuto)": conteggi["piú"],
    })   # A differenza dei dizionari normali, Counter restituisce 0 (senza KeyError) se la chiave cercata non è presente nel canto

df_accenti = pd.DataFrame(righe_accenti)
print(df_accenti.to_string(index=False))

"""
RISPOSTA
Origine del problema: le trascrizioni su Wikisource derivano da scansioni di edizioni a stampa storiche.
Gli accenti sono segni piccoli e possono essere riconosciuti o trascritti in modo incoerente tra un canto e l'altro.
"""



# --- PUNTO 1C: Verifica dopo la normalizzazione con translate(ACCENTI) ---
print("\n\nPUNTO 1C) Conteggio 'più' vs 'piú' dopo la normalizzazione")

# Stesso procedimento del punto 1B, ma attivando normalizza=True:
# tutte le occorrenze di 'piú' vengono convertite in 'più' (la colonna 'piú' diventa 0)
righe_norm = []
for canto in range(1, 21):
    conteggi_norm = Counter(estrai_parole(leggi_canto(canto, normalizza=True)))
    righe_norm.append({
        "canto": canto,
        "più": conteggi_norm["più"],
        "piú": conteggi_norm["piú"],
    })
df_norm = pd.DataFrame(righe_norm)
print(df_norm.to_string(index=False))
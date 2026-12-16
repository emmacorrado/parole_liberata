"""
Punto 1 del progetto: Il corpus, e un problema nascosto.
Lettura dei 20 canti della Gerusalemme liberata, costruzione del DataFrame
riassuntivo e normalizzazione degli accenti.
"""

from collections import Counter
import re
import pandas as pd


ACCENTI = str.maketrans("áíúïüëäöñêîôû", "àìùiueaoaeiou")


def leggi_canto(numero_canto, normalizza=False):
    """Legge il file del canto indicato e restituisce il testo in minuscolo."""
    nome_file = f"poemi/liberata/liberata-{numero_canto:02d}.txt"
    with open(nome_file, "r", encoding="utf-8") as f:
        testo = f.read().lower()

    if normalizza:
        testo = testo.translate(ACCENTI)

    return testo


def estrai_parole(testo):
    """Estrae e restituisce la lista delle parole del testo usando re.findall."""
    return re.findall(r"\w+", testo)


# --- PUNTO 1a: Costruzione del DataFrame del corpus ---
righe = []
for canto in range(1, 21):
    testo = leggi_canto(canto, normalizza=False)
    # Nei file c'è una riga vuota tra una strofa e l'altra
    ottave = testo.strip().split("\n\n")
    parole = estrai_parole(testo)
    parole_diverse = set(parole)

    righe.append({
        "canto": canto,
        "ottave": len(ottave),
        "parole": len(parole),
        "parole_diverse": len(parole_diverse),
    })

df_corpus = pd.DataFrame(righe)     #df_corpus = DataFrame del corpus
print("\nPUNTO 1A) Riepilogo dei 20 canti della Gerusalemme liberata")
print(df_corpus.to_string(index=False))

# --- PUNTO 1b: Confronto parole frequenti (Canto I vs Canto V) e accenti ---
parole_canto_1 = estrai_parole(leggi_canto(1, normalizza=False))
parole_canto_5 = estrai_parole(leggi_canto(5, normalizza=False))

print("\nPUNTO 1B)")
print("Top 50 parole Canto I")
print(Counter(parole_canto_1).most_common(50))

print("\nTop 50 parole Canto V")
print(Counter(parole_canto_5).most_common(50))

print("\nConteggio 'più' vs 'piú' canto per canto (prima della normalizzazione)")
righe_accenti = []
for canto in range(1, 21):
    conteggi = Counter(estrai_parole(leggi_canto(canto, normalizza=False)))
    righe_accenti.append({
        "canto": canto,
        "più (grave)": conteggi["più"],
        "piú (acuto)": conteggi["piú"],
    })
df_accenti = pd.DataFrame(righe_accenti)
print(df_accenti.to_string(index=False))

# --- PUNTO 1c: Verifica dopo la normalizzazione con translate(ACCENTI) ---
print("\n1C) Conteggio 'più' vs 'piú' dopo la normalizzazione")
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
"""
Scarica i 20 canti della Gerusalemme liberata (edizione 1930) da it.wikisource.org
e li salva in poemi/liberata/liberata-01.txt ... liberata-20.txt:
un verso per riga, ottave separate da una riga vuota.
"""

import json
import os
import re
import time
import urllib.error
import urllib.parse
import urllib.request

CANTI = ["primo", "secondo", "terzo", "quarto", "quinto", "sesto", "settimo",
         "ottavo", "nono", "decimo", "undicesimo", "dodicesimo", "tredicesimo",
         "quattordicesimo", "quindicesimo", "sedicesimo", "diciassettesimo",
         "diciottesimo", "diciannovesimo", "ventesimo"]


def scarica(titoli):
    """Restituisce un dizionario {titolo: wikitesto} per le pagine di Wikisource indicate (max 50)."""
    parametri = urllib.parse.urlencode({
        "action": "query", "prop": "revisions", "rvprop": "content", "rvslots": "main",
        "format": "json", "formatversion": 2, "titles": "|".join(titoli)})
    richiesta = urllib.request.Request("https://it.wikisource.org/w/api.php?" + parametri,
                                       headers={"User-Agent": "parole-liberata/1.0"})
    while True:
        try:
            with urllib.request.urlopen(richiesta) as risposta:
                pagine = json.load(risposta)["query"]["pages"]
            break
        except urllib.error.HTTPError as errore:
            if errore.code != 429:  # 429 = troppe richieste: aspettiamo e riproviamo
                raise
            attesa = int(errore.headers.get("Retry-After", 30))
            print(f"Wikisource chiede di rallentare: attendo {attesa} secondi...")
            time.sleep(attesa)
    time.sleep(1)  # una pausa tra le richieste, per non sovraccaricare Wikisource
    return {p["title"]: p["revisions"][0]["slots"]["main"]["content"] for p in pagine}


os.makedirs("poemi/liberata", exist_ok=True)

# Le pagine dei canti dicono solo da quale a quale pagina del libro scansionato prendere il testo
titoli_canti = [f"Gerusalemme liberata (1930)/Canto {nome}" for nome in CANTI]
indici = scarica(titoli_canti)

for numero, titolo in enumerate(titoli_canti, start=1):
    libro, prima, ultima = re.search(r'index="(.+?)" from="(\d+)" to="(\d+)"', indici[titolo]).groups()
    titoli_pagine = [f"Pagina:{libro}/{n}" for n in range(int(prima), int(ultima) + 1)]
    pagine = scarica(titoli_pagine)

    # Unisce, in ordine, il contenuto dei blocchi <poem> di tutte le pagine del canto
    versi = ""
    for t in titoli_pagine:
        versi += "\n".join(re.findall(r"<poem>(.*?)</poem>", pagine[t], re.DOTALL)) + "\n"

    # Ogni ottava inizia con il marcatore {{o|N|...}}: lo sostituiamo con una riga vuota
    versi = re.sub(r"\{\{o\|.*?\}\}", "\n", versi)
    # {{Ec|errato|corretto}} è un errata corrige: teniamo solo la forma corretta
    versi = re.sub(r"\{\{Ec\|.*?\|(.*?)\}\}", r"\1", versi)
    righe = [riga.strip().lstrip(":") for riga in versi.split("\n")]
    canto = re.sub(r"\n{3,}", "\n\n", "\n".join(righe)).strip() + "\n"

    with open(f"poemi/liberata/liberata-{numero:02d}.txt", "w", encoding="utf-8") as f:
        f.write(canto)
    print(f"Canto {numero} salvato")

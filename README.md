# Le parole di ogni canto: parole chiave nella *Gerusalemme liberata*

Progetto del corso **Laboratorio: Introduzione alla programmazione in Python** (a.a. 2026–2027).  
In questa consegna sono stati svolti i **punti 1, 2 e 3** della traccia parole_liberata (`punto1.py`, `punto2.py`, `punto3.py`).

---

## Come usare

```bash
git clone https://github.com/emmacorrado/parole_liberata.git
cd parole_liberata
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python3 scarica_liberata.py   # potrebbe richiedere più tempo degli altri comandi
python3 punto1.py
python3 punto2.py
python3 punto3.py
```

`scarica_liberata.py` scarica i 20 canti da `it.wikisource.org` e li salva in `poemi/liberata/`.

> **Nota:** i risultati riportati di seguito possono variare leggermente. Ogni volta che si esegue `scarica_liberata.py`, i canti vengono scaricati di nuovo da Wikisource, e i testi potrebbero aver subito aggiornamenti (ad esempio correzioni della trascrizione) rispetto a quelli usati per questa analisi.

---

## 1. La domanda

Nelle edizioni antiche ogni canto della *Gerusalemme liberata* è preceduto da un argomento, un'ottava che ne riassume il contenuto. Si può ottenere qualcosa di simile in modo automatico, chiedendo al testo quali parole caratterizzano ciascun canto?<br>
Questo progetto (punti 1, 2 e 3) costruisce a mano, con NumPy, il TF-IDF dei venti canti e ne ricava le parole chiave; alla fine, le parole chiave vengono confrontate con il contenuto dei canti.

---

## 2. Dati e struttura del progetto

* **Opera ed edizione:** *Gerusalemme liberata* di Torquato Tasso, edizione tratta da `it.wikisource.org`.
* **File utilizzati:** 20 file di testo semplice (`liberata-01.txt`, …, `liberata-20.txt`) collocati localmente in `poemi/liberata/`. 
Ogni verso occupa una riga e le ottave sono separate da una riga vuota. 
I file dei testi non sono inclusi nel repository (esclusi tramite `.gitignore`).
* **Librerie utilizzate:** libreria standard di Python (`re`, `collections.Counter`), **NumPy** e **Pandas**.
* **Struttura del codice:**
  * `punto1.py` — lettura dei canti, costruzione del DataFrame riassuntivo del corpus, individuazione e normalizzazione dell'incongruenza negli accenti.
  * `punto2.py` — costruzione manuale del vocabolario, della matrice documenti-termini e delle matrici/vettori TF, DF, IDF e TF-IDF con NumPy; verifica manuale su 3 ottave.
  * `punto3.py` — estrazione delle 10 parole con TF-IDF più alto per ogni canto e analisi di dettaglio (`df`) per i canti II, XII, XIII e XVI.

---

## 3. Scelte metodologiche e perché

1. **Estrazione delle parole (tokenizzazione):** è stata usata l'espressione regolare vista a lezione, `re.findall(r"\w+", testo.lower())`. Questo scelta semplifica l'analisi uniformando maiuscole e minuscole ed eliminando spazi e punteggiatura, ma spezza le parole apostrofate (es. `l'arme` → `l`, `arme`) e mantiene separate le diverse forme flesse.
2. **Divisione in ottave:** sfruttando il formato dei file, ogni canto è stato suddiviso con `testo.strip().split("\n\n")`, che separa esattamente in corrispondenza delle righe vuote tra una strofa e l'altra.
3. **Normalizzazione degli accenti (prima della tokenizzazione):** confrontando le 50 parole più frequenti del Canto I e del Canto V è emersa una doppia grafia per la stessa parola (`più` con accento grave e `piú` con accento acuto). Il problema deriva dal modo in cui nascono le trascrizioni su Wikisource: scansioni di edizioni storiche a stampa in cui segni piccoli come gli accenti possono essere riconosciuti o trascritti in modo incoerente tra un canto e l'altro.
   * Per evitarlo è stata applicata `testo.translate(ACCENTI)` con:
     ```python
     ACCENTI = str.maketrans("áíúïüëäöñêîôû", "àìùiueaoaeiou")
     ```

   * **Perché è necessaria:** senza questa correzione, `più` e `piú` sarebbero due colonne distinte nel vocabolario. Una parola comunissima presente in tutti i 20 canti — che dovrebbe avere $df = 20$ e quindi $idf = \log_{10}(20/20) = 0$ — verrebbe divisa in due varianti con $df < 20$, ricevendo un peso $idf > 0$ artificiale e rischiando di falsare proprio le parole più frequenti.
4. **Formula TF-IDF implementata a mano (NumPy):**
   * `tf = conteggi / conteggi.sum(axis=1, keepdims=True)` (frequenza relativa, per rendere confrontabili canti di lunghezza molto diversa, dai 3.940 token del Canto XV agli 8.619 del Canto XX).
   * `df = (conteggi > 0).sum(axis=0)` (in quanti canti compare ogni parola almeno una volta).
   * `idf = np.log10(n_documenti / df)` (logaritmo in base 10, che annulla il peso delle parole presenti in tutti i canti e comprime le rarità estreme).
   * `tfidf = tf * idf` (calcolato tramite broadcasting).

---

## 4. Risultati principali

### 4.1 Il corpus e la correzione degli accenti (`punto1.py`)

Il poema comprende complessivamente **1.917 ottave** e **114.453 parole (token)**. Il canto più breve è il **XV** (66 ottave, 3.940 parole, 1.548 diverse), mentre il più lungo è il **XX** (144 ottave, 8.619 parole, 2.636 diverse).

| Canto | Ottave | Parole | Parole diverse | `più` (prima) | `piú` (prima) | `più` (dopo) | `piú` (dopo) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | 90 | 5254 | 2014 | 32 | 2 | 34 | 0 |
| 2 | 97 | 5874 | 2005 | 21 | 0 | 21 | 0 |
| 3 | 76 | 4581 | 1699 | 26 | 1 | 27 | 0 |
| 4 | 96 | 5820 | 2022 | 27 | 9 | 36 | 0 |
| 5 | 92 | 5482 | 1864 | 0 | 32 | 32 | 0 |
| 6 | 114 | 6725 | 2168 | 0 | 24 | 24 | 0 |
| 7 | 122 | 7374 | 2373 | 0 | 31 | 31 | 0 |
| 8 | 85 | 5088 | 1806 | 0 | 20 | 20 | 0 |
| 9 | 99 | 6007 | 2055 | 3 | 28 | 31 | 0 |
| 10 | 78 | 4720 | 1762 | 0 | 29 | 29 | 0 |
| 11 | 86 | 5038 | 1830 | 0 | 27 | 27 | 0 |
| 12 | 105 | 6422 | 2113 | 0 | 26 | 26 | 0 |
| 13 | 80 | 4717 | 1813 | 0 | 32 | 32 | 0 |
| 14 | 79 | 4689 | 1769 | 0 | 20 | 20 | 0 |
| 15 | 66 | 3940 | 1548 | 0 | 17 | 17 | 0 |
| 16 | 75 | 4478 | 1759 | 0 | 25 | 25 | 0 |
| 17 | 97 | 5743 | 2091 | 0 | 28 | 28 | 0 |
| 18 | 105 | 6200 | 2210 | 0 | 35 | 35 | 0 |
| 19 | 131 | 7682 | 2482 | 0 | 49 | 49 | 0 |
| 20 | 144 | 8619 | 2636 | 0 | 47 | 47 | 0 |

Prima della pulizia, nei primi quattro canti prevale `più`, mentre dal V in poi (con la sola eccezione di 3 casi nel IX) domina `piú`. Dopo la normalizzazione la colonna `piú` si azzera ovunque e le occorrenze risultano unificate sotto `più`.

### 4.2 Dimensioni degli array e verifica manuale (`punto2.py`)

Dopo la normalizzazione, il vocabolario della *Gerusalemme liberata* conta **12.267 parole diverse**. Gli array ottenuti sui 20 canti hanno le seguenti dimensioni:

* `conteggi`: `(20, 12267)`
* `tf`: `(20, 12267)`
* `df`: `(12267,)`
* `idf`: `(12267,)`
* `tfidf`: `(20, 12267)`

Per verificare la correttezza del codice sono state trattate come mini-corpus le prime tre ottave del Canto I (lunghezze: **66**, **60** e **56** parole), controllando a mano tre parole rappresentative:

| Parola | `df` | `idf` | Ottava 1 (tf → tf-idf) | Ottava 2 (tf → tf-idf) | Ottava 3 (tf → tf-idf) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `che` | 3 | `0.000000` | `1/66 = 0.015152` → `0.000000` | `2/60 = 0.033333` → `0.000000` | `2/56 = 0.035714` → `0.000000` |
| `a` | 2 | `0.176091` | `1/66 = 0.015152` → `0.002668` | `0/60 = 0.000000` → `0.000000` | `1/56 = 0.017857` → `0.003144` |
| `acquisto` | 1 | `0.477121` | `1/66 = 0.015152` → `0.007229` | `0/60 = 0.000000` → `0.000000` | `0/56 = 0.000000` → `0.000000` |

I valori prodotti dal codice coincidono con quelli calcolati manualmente.

### 4.3 Le parole chiave dei quattro canti analizzati (`punto3.py`)

Il DataFrame finale (`20 × 11`) raccoglie le 10 parole con TF-IDF più alto per ogni canto. Di seguito i risultati con il relativo `df` per i quattro canti confrontati con la trama:

* **Canto II** (Olindo e Sofronia; ambasceria di Alete): `alete` (1), `rogo` (1), `furto` (4), `olindo` (1), `sofronia` (1), `sola` (8), `speri` (3), `potranno` (2), `unito` (2), `vengo` (4).
* **Canto XII** (storia e morte di Clorinda): `latte` (2), `fèsti` (1), `lasso` (5), `battesmo` (2), `fosti` (2), `arsete` (1), `celai` (1), `corri` (1), `dalli` (1), `esclusa` (1).
* **Canto XIII** (incantesimo della selva di Saron e siccità): `selva` (6), `bosco` (6), `arsura` (2), `chimera` (1), `fischia` (1), `fresca` (1), `temuto` (3), `caldo` (5), `siasi` (5), `prodigi` (4).
* **Canto XVI** (giardino di Armida e abbandono da parte di Rinaldo): `beltà` (5), `baci` (3), `specchio` (2), `sprezzata` (2), `alpina` (1), `antonio` (1), `apriche` (1), `cogliam` (1), `fico` (1), `gelato` (1).

---

## 5. Analisi critica e limiti del metodo

Il confronto con il valore di `df` permette di capire **perché** una parola entri nella top 10 e dove il TF-IDF funzioni bene o fallisca:

* **Dove funziona bene:** quando un nome proprio o un termine centrale della trama compare quasi solo in un determinato canto (`df = 1`), l'IDF raggiunge il valore massimo ($\log_{10}(20/1) \approx 1.301$) e porta subito in evidenza protagonisti ed episodi chiave. È il caso di `alete`, `rogo`, `olindo` e `sofronia` nel Canto II, di `arsete` e `battesmo` nel XII, o di `selva`, `bosco`, `arsura`, `caldo` e `prodigi` nel XIII, nonché di `beltà`, `baci` e `specchio` nel XVI.
* **Parole rare "per caso" (`df = 1` o `2`):** senza lemmatizzazione né filtraggio semantico, forme verbali o termini generici che Tasso utilizza casualmente in un solo canto ottengono comunque il bonus massimo dell'IDF e occupano posizioni alte pur non riassumendo la trama (es. `potranno`, `unito` o `speri` nel Canto II; `fèsti`, `fosti`, `celai`, `corri` nel XII).
* **Picchi di ripetizione di parole comuni (`df` alto):** anche termini presenti in molti canti (quindi con IDF basso) possono rientrare nella top 10 se concentrati in gran numero in un singolo canto, come avviene per `sola` (`df = 8`) nel Canto II o `siasi` (`df = 5`) nel XIII.
* **Forme diverse della stessa parola:** poiché non viene applicato *stemming* né lemmatizzazione, varianti dello stesso nome o concetto occupano colonne separate e disperdono il proprio peso (nell'intera tabella emergono ad esempio `dudon` / `dudone` nel Canto III e `vafrino` / `vafrin` nel Canto XIX).
* **Assenza di nomi centrali ma ricorrenti:** personaggi presenti in molti canti (come `clorinda` nel XII o `armida` e `rinaldo` nel XVI) risultano penalizzati dall'IDF e possono restare fuori dalle prime dieci posizioni proprio nei canti in cui sono protagonisti.
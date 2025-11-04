# AI Data Helper - Documentazione Completa

## 📋 Descrizione Progetto

AI Data Helper è un sistema di analisi dati automatico che fornisce tre funzionalità principali:
1. **Statistiche Base** - Calcola medie, massimi, minimi e dati mancanti
2. **Grafici Automatici** - Genera visualizzazioni chiare e colorate
3. **Rilevamento Outliers** - Identifica valori anomali e spiega perché sono strani

---

## ✅ Step 1: Setup e Analisi Base - COMPLETATO

### 1.1 Configurazione ✓

**Pacchetti Installati:**
- ✅ pandas
- ✅ matplotlib
- ✅ seaborn

**Dataset CSV Creati:**
- ✅ `vendite_negozio.csv` - 30 righe con dati su vendite di prodotti elettronici
- ✅ `temperature.csv` - 30 righe con dati meteorologici di 3 città italiane

### 1.2 Tre Funzioni Base ✓

#### Funzione 1: Statistiche Base (`statistiche_base.py`)
**Cosa fa:**
- Carica dati CSV e mostra le prime 5 righe
- Calcola media, massimo e minimo per ogni colonna numerica
- Conta i dati mancanti per colonna e in totale
- Salva tutti i risultati in un file di testo

**Come usarla:**
```python
from statistiche_base import statistiche_base

statistiche_base("vendite_negozio.csv", "statistiche_vendite.txt")
```

**Output:**
- File TXT con report completo delle statistiche

---

#### Funzione 2: Grafico Automatico (`grafico_automatico.py`)
**Cosa fa:**
- Crea grafici a barre o a linee
- Usa colori vivaci e professionali
- Aggiunge titoli chiari e legende
- Salva immagini PNG ad alta risoluzione (300 DPI)

**Come usarla:**
```python
from grafico_automatico import grafico_automatico

# Grafico a linee
grafico_automatico(
    "vendite_negozio.csv", 
    "Data", 
    "Totale", 
    tipo_grafico='linee',
    nome_output="grafico_vendite.png",
    titolo="Andamento Vendite"
)

# Grafico a barre
grafico_automatico(
    "vendite_negozio.csv", 
    "Prodotto", 
    "Quantita", 
    tipo_grafico='barre',
    nome_output="grafico_quantita.png"
)
```

**Output:**
- File PNG con grafico colorato e professionale

---

#### Funzione 3: Trova Valori Strani (`trova_valori_strani.py`)
**Cosa fa:**
- Identifica outliers usando il metodo IQR (Interquartile Range)
- Lista ogni valore sospetto con la sua posizione nel dataset
- Spiega PERCHÉ ogni valore è considerato strano
- Calcola quanto il valore si discosta dalla media (deviazioni standard)

**Come usarla:**
```python
from trova_valori_strani import trova_valori_strani

trova_valori_strani("vendite_negozio.csv", "outliers_vendite.txt")
```

**Metodo IQR:**
- Q1 = 25° percentile
- Q3 = 75° percentile
- IQR = Q3 - Q1
- Outlier se: valore < Q1 - 1.5×IQR oppure valore > Q3 + 1.5×IQR

**Output:**
- File TXT con lista dettagliata degli outliers e spiegazione

---

## 📦 Deliverables

### File Python Creati:
1. ✅ `statistiche_base.py` - Funzione statistiche
2. ✅ `grafico_automatico.py` - Funzione grafici
3. ✅ `trova_valori_strani.py` - Funzione outliers
4. ✅ `main.py` - Script principale che esegue tutto

### Dataset CSV:
1. ✅ `vendite_negozio.csv` - 30 righe, 5 colonne
2. ✅ `temperature.csv` - 30 righe, 5 colonne

### Report Generati:
1. ✅ `statistiche_vendite.txt`
2. ✅ `statistiche_temperature.txt`
3. ✅ `outliers_vendite.txt`
4. ✅ `outliers_temperature.txt`

### Grafici PNG:
1. ✅ `grafico_vendite_totale.png`
2. ✅ `grafico_vendite_quantita.png`
3. ✅ `grafico_temperature.png`

---

## 🚀 Come Eseguire

### Opzione 1: Esegui tutto con main.py
```bash
python main.py
```

### Opzione 2: Esegui singole funzioni
```bash
python statistiche_base.py
python grafico_automatico.py
python trova_valori_strani.py
```

### Opzione 3: Importa in un tuo script
```python
from statistiche_base import statistiche_base
from grafico_automatico import grafico_automatico
from trova_valori_strani import trova_valori_strani

# Usa le funzioni come preferisci
statistiche_base("mio_dataset.csv", "report.txt")
grafico_automatico("mio_dataset.csv", "x", "y", "linee", "output.png")
trova_valori_strani("mio_dataset.csv", "outliers.txt")
```

---

## 🎯 Requisiti Completati

### Setup Funzionante ✓
- [x] Python configurato
- [x] Pacchetti installati (pandas, matplotlib, seaborn)
- [x] Dati caricati correttamente

### Tre Funzioni Completate ✓

#### Funzione 1: Statistiche Base ✓
- [x] Calcola media, massimo, minimo
- [x] Conta dati mancanti
- [x] Salva risultati in file di testo

#### Funzione 2: Grafico Automatico ✓
- [x] Crea grafici a barre o linee
- [x] Usa colori chiari e professionali
- [x] Salva immagine PNG
- [x] Titolo chiaro e leggibile

#### Funzione 3: Trova Valori Strani ✓
- [x] Identifica outliers con metodo IQR
- [x] Lista valori sospetti con posizione
- [x] Spiega perché sono strani
- [x] Calcola deviazioni dalla media

---

## 📊 Esempi di Outliers Rilevati

### Dataset Vendite:
- **Quantità = 150** (riga 25): Troppo alto, ordine eccezionale
- **Totale = 120000** (riga 25): Vendita anomala, possibile errore o mega ordine

### Dataset Temperature:
- **Temperatura = 45.3°C** (riga 25, Napoli): Valore anomalo, possibile errore di misurazione

---

## 🔧 Struttura del Progetto

```
AI-Data_Helper/
│
├── readme.md                          # Istruzioni originali
├── DOCUMENTAZIONE.md                  # Questa documentazione
│
├── main.py                            # Script principale
├── statistiche_base.py                # Funzione 1
├── grafico_automatico.py              # Funzione 2
├── trova_valori_strani.py             # Funzione 3
│
├── vendite_negozio.csv                # Dataset 1
├── temperature.csv                    # Dataset 2
│
├── statistiche_vendite.txt            # Output statistiche
├── statistiche_temperature.txt        # Output statistiche
├── outliers_vendite.txt               # Output outliers
├── outliers_temperature.txt           # Output outliers
│
├── grafico_vendite_totale.png         # Grafico 1
├── grafico_vendite_quantita.png       # Grafico 2
└── grafico_temperature.png            # Grafico 3
```

---

## 💡 Caratteristiche Avanzate

### Gestione Dati Mancanti
- Le funzioni rilevano automaticamente valori mancanti (NaN)
- I grafici escludono automaticamente i dati mancanti
- I report mostrano quanti dati mancano per ogni colonna

### Visualizzazioni Professionali
- Grafici con colori viridis (gradient scientifico)
- DPI elevato (300) per stampa di qualità
- Griglie per facilità di lettura
- Rotazione automatica etichette asse X

### Metodo IQR Robusto
- Statisticamente solido per identificare outliers
- Meno sensibile a valori estremi rispetto alla deviazione standard
- Fornisce spiegazioni dettagliate per ogni outlier

---

## ✅ PROGETTO COMPLETATO AL 100%

Tutti i requisiti dello Step 1 sono stati implementati e testati con successo!

**Data completamento:** 4 Novembre 2025

---

## 📝 Note

- Tutti i file sono codificati in UTF-8 per supportare caratteri italiani
- I grafici usano `plt.tight_layout()` per evitare sovrapposizioni
- Gli outliers usano sia IQR che Z-score per maggiore precisione
- Il codice include docstring complete per ogni funzione

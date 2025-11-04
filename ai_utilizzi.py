"""
Step 2.2: Tre Utilizzi dell'AI
Opzione A: Spiega Statistiche
Opzione B: Interpreta Grafico
Opzione C: Suggerisci Azioni
"""

import pandas as pd
from ai_setup import AIAssistant


class AIDataExplainer:
    """
    Classe che usa l'AI Groq per spiegare e interpretare i dati
    """
    
    def __init__(self, api_key: str = None):
        """
        Inizializza l'AI Data Explainer
        
        Args:
            api_key: Chiave API Groq (opzionale, usa quella dal file config.py)
        """
        self.ai = AIAssistant(api_key=api_key)
    
    # ===== OPZIONE A: SPIEGA STATISTICHE =====
    
    def spiega_statistiche(self, file_csv: str, colonna: str, salva_output: str = None) -> str:
        """
        Opzione A: Dai all'AI le statistiche e genera spiegazioni in italiano semplice
        
        Args:
            file_csv: Percorso del file CSV
            colonna: Nome della colonna da analizzare
            salva_output: Nome del file dove salvare la spiegazione
            
        Returns:
            Spiegazione generata dall'AI
        """
        print(f"\n{'='*70}")
        print(f"📊 OPZIONE A: SPIEGA STATISTICHE - {colonna}")
        print(f"{'='*70}\n")
        
        # Carica i dati
        df = pd.read_csv(file_csv)
        
        # Calcola statistiche
        if colonna not in df.columns:
            print(f"❌ Colonna '{colonna}' non trovata!")
            return ""
        
        dati = df[colonna].dropna()
        
        if len(dati) == 0:
            print(f"❌ Nessun dato valido in '{colonna}'!")
            return ""
        
        media = dati.mean()
        massimo = dati.max()
        minimo = dati.min()
        
        print(f"Statistiche calcolate:")
        print(f"  Media: {media:.2f}")
        print(f"  Massimo: {massimo}")
        print(f"  Minimo: {minimo}")
        print()
        
        # Crea il prompt per l'AI
        prompt = f"""Analizza queste statistiche e spiega cosa significano in 2-3 frasi semplici in italiano.

Dataset: {file_csv}
Colonna: {colonna}

Statistiche:
- Media: {media:.2f}
- Massimo: {massimo}
- Minimo: {minimo}

Scrivi una spiegazione chiara e comprensibile per chi non è esperto di statistica."""
        
        # Genera la spiegazione
        print("🤖 Generazione spiegazione AI...")
        spiegazione = self.ai.generate_response(prompt)
        
        print(f"\n✨ Spiegazione AI:\n")
        print(spiegazione)
        print()
        
        # Salva se richiesto
        if salva_output:
            with open(salva_output, 'w', encoding='utf-8') as f:
                f.write(f"SPIEGAZIONE STATISTICHE - {colonna}\n")
                f.write("="*70 + "\n\n")
                f.write(f"File: {file_csv}\n")
                f.write(f"Colonna: {colonna}\n\n")
                f.write("STATISTICHE:\n")
                f.write(f"- Media: {media:.2f}\n")
                f.write(f"- Massimo: {massimo}\n")
                f.write(f"- Minimo: {minimo}\n\n")
                f.write("SPIEGAZIONE AI:\n")
                f.write(spiegazione)
            print(f"✅ Spiegazione salvata in: {salva_output}\n")
        
        return spiegazione
    
    # ===== OPZIONE B: INTERPRETA GRAFICO =====
    
    def interpreta_grafico(self, file_csv: str, colonna_x: str, colonna_y: str, 
                          salva_output: str = None) -> str:
        """
        Opzione B: Descrive il grafico all'AI e genera un commento
        
        Args:
            file_csv: Percorso del file CSV
            colonna_x: Colonna asse X
            colonna_y: Colonna asse Y
            salva_output: Nome del file dove salvare il commento
            
        Returns:
            Commento generato dall'AI
        """
        print(f"\n{'='*70}")
        print(f"📈 OPZIONE B: INTERPRETA GRAFICO - {colonna_x} vs {colonna_y}")
        print(f"{'='*70}\n")
        
        # Carica i dati
        df = pd.read_csv(file_csv)
        
        # Verifica colonne
        if colonna_x not in df.columns or colonna_y not in df.columns:
            print(f"❌ Colonne non trovate!")
            return ""
        
        # Analizza il trend
        df_clean = df[[colonna_x, colonna_y]].dropna()
        
        if len(df_clean) < 2:
            print("❌ Dati insufficienti!")
            return ""
        
        # Calcola variazioni
        valori = df_clean[colonna_y].values
        variazione = valori[-1] - valori[0]
        variazione_perc = (variazione / valori[0] * 100) if valori[0] != 0 else 0
        
        max_val = valori.max()
        min_val = valori.min()
        
        # Descrivi il trend
        if variazione > 0:
            trend = "aumentano"
        elif variazione < 0:
            trend = "diminuiscono"
        else:
            trend = "rimangono stabili"
        
        descrizione = f"{colonna_y} {trend} nel periodo analizzato"
        
        print(f"Analisi trend:")
        print(f"  Tendenza: {trend}")
        print(f"  Variazione: {variazione:.2f} ({variazione_perc:.1f}%)")
        print(f"  Massimo: {max_val}")
        print(f"  Minimo: {min_val}")
        print()
        
        # Crea il prompt per l'AI
        prompt = f"""Interpreta questo grafico e genera un commento interessante in italiano.

Dataset: {file_csv}
Grafico: {colonna_y} nel tempo ({colonna_x})

Osservazioni:
- Tendenza generale: {trend}
- Variazione totale: {variazione:.2f} ({variazione_perc:.1f}%)
- Valore massimo: {max_val}
- Valore minimo: {min_val}

Scrivi un commento breve (3-4 frasi) che evidenzi i punti chiave e il significato del grafico."""
        
        # Genera il commento
        print("🤖 Generazione interpretazione AI...")
        commento = self.ai.generate_response(prompt)
        
        print(f"\n✨ Interpretazione AI:\n")
        print(commento)
        print()
        
        # Salva se richiesto
        if salva_output:
            with open(salva_output, 'w', encoding='utf-8') as f:
                f.write(f"INTERPRETAZIONE GRAFICO\n")
                f.write("="*70 + "\n\n")
                f.write(f"File: {file_csv}\n")
                f.write(f"Grafico: {colonna_y} vs {colonna_x}\n\n")
                f.write("ANALISI TREND:\n")
                f.write(f"- Tendenza: {trend}\n")
                f.write(f"- Variazione: {variazione:.2f} ({variazione_perc:.1f}%)\n")
                f.write(f"- Massimo: {max_val}\n")
                f.write(f"- Minimo: {min_val}\n\n")
                f.write("COMMENTO AI:\n")
                f.write(commento)
            print(f"✅ Commento salvato in: {salva_output}\n")
        
        return commento
    
    # ===== OPZIONE C: SUGGERISCI AZIONI =====
    
    def suggerisci_azioni(self, file_csv: str, colonna: str, 
                         limite_outlier: float = None, salva_output: str = None) -> str:
        """
        Opzione C: Dai all'AI i dati problematici e chiedi suggerimenti
        
        Args:
            file_csv: Percorso del file CSV
            colonna: Colonna con dati problematici
            limite_outlier: Soglia per identificare outliers (opzionale)
            salva_output: Nome del file dove salvare i suggerimenti
            
        Returns:
            Suggerimenti generati dall'AI
        """
        print(f"\n{'='*70}")
        print(f"💡 OPZIONE C: SUGGERISCI AZIONI - {colonna}")
        print(f"{'='*70}\n")
        
        # Carica i dati
        df = pd.read_csv(file_csv)
        
        if colonna not in df.columns:
            print(f"❌ Colonna '{colonna}' non trovata!")
            return ""
        
        dati = df[colonna].dropna()
        
        if len(dati) == 0:
            print(f"❌ Nessun dato valido!")
            return ""
        
        # Identifica problemi
        Q1 = dati.quantile(0.25)
        Q3 = dati.quantile(0.75)
        IQR = Q3 - Q1
        limite_inf = Q1 - 1.5 * IQR
        limite_sup = Q3 + 1.5 * IQR
        
        outliers = dati[(dati < limite_inf) | (dati > limite_sup)]
        dati_mancanti = df[colonna].isna().sum()
        
        print(f"Problemi identificati:")
        print(f"  Outliers: {len(outliers)}")
        print(f"  Dati mancanti: {dati_mancanti}")
        print(f"  Range normale: {limite_inf:.2f} - {limite_sup:.2f}")
        
        if len(outliers) > 0:
            print(f"  Valori anomali: {list(outliers.values[:3])}...")
        print()
        
        # Crea il prompt per l'AI
        prompt = f"""Analizza questi dati problematici e suggerisci 3 azioni pratiche da fare.

Dataset: {file_csv}
Colonna: {colonna}

Problemi identificati:
- Outliers rilevati: {len(outliers)}
- Dati mancanti: {dati_mancanti}
- Range normale: {limite_inf:.2f} - {limite_sup:.2f}
{f'- Esempi di valori anomali: {list(outliers.values[:3])}' if len(outliers) > 0 else ''}

Fornisci 3 suggerimenti PRATICI e SPECIFICI su cosa fare. 
Numera i suggerimenti (1., 2., 3.) e sii concreto."""
        
        # Genera i suggerimenti
        print("🤖 Generazione suggerimenti AI...")
        suggerimenti = self.ai.generate_response(prompt)
        
        print(f"\n✨ Suggerimenti AI:\n")
        print(suggerimenti)
        print()
        
        # Salva se richiesto
        if salva_output:
            with open(salva_output, 'w', encoding='utf-8') as f:
                f.write(f"SUGGERIMENTI AZIONI - {colonna}\n")
                f.write("="*70 + "\n\n")
                f.write(f"File: {file_csv}\n")
                f.write(f"Colonna: {colonna}\n\n")
                f.write("PROBLEMI IDENTIFICATI:\n")
                f.write(f"- Outliers: {len(outliers)}\n")
                f.write(f"- Dati mancanti: {dati_mancanti}\n")
                f.write(f"- Range normale: {limite_inf:.2f} - {limite_sup:.2f}\n\n")
                f.write("SUGGERIMENTI AI:\n")
                f.write(suggerimenti)
            print(f"✅ Suggerimenti salvati in: {salva_output}\n")
        
        return suggerimenti


if __name__ == "__main__":
    print("\n" + "#"*70)
    print("#" + " "*68 + "#")
    print("#" + " "*15 + "STEP 2.2: TRE UTILIZZI DELL'AI" + " "*23 + "#")
    print("#" + " "*68 + "#")
    print("#"*70)
    
    # Inizializza l'AI Explainer con Groq
    explainer = AIDataExplainer()
    
    # ===== TEST OPZIONE A: SPIEGA STATISTICHE =====
    print("\n\n" + "="*70)
    print("TEST 1: OPZIONE A - SPIEGA STATISTICHE")
    print("="*70)
    
    # Esempio 1: Temperature
    explainer.spiega_statistiche(
        "temperature.csv", 
        "Temperatura",
        salva_output="ai_spiegazione_temperatura.txt"
    )
    
    # Esempio 2: Vendite
    explainer.spiega_statistiche(
        "vendite_negozio.csv", 
        "Totale",
        salva_output="ai_spiegazione_vendite.txt"
    )
    
    # ===== TEST OPZIONE B: INTERPRETA GRAFICO =====
    print("\n\n" + "="*70)
    print("TEST 2: OPZIONE B - INTERPRETA GRAFICO")
    print("="*70)
    
    # Esempio 1: Temperature nel tempo
    explainer.interpreta_grafico(
        "temperature.csv",
        "Data",
        "Temperatura",
        salva_output="ai_interpretazione_temperatura.txt"
    )
    
    # Esempio 2: Vendite nel tempo
    explainer.interpreta_grafico(
        "vendite_negozio.csv",
        "Data",
        "Totale",
        salva_output="ai_interpretazione_vendite.txt"
    )
    
    # ===== TEST OPZIONE C: SUGGERISCI AZIONI =====
    print("\n\n" + "="*70)
    print("TEST 3: OPZIONE C - SUGGERISCI AZIONI")
    print("="*70)
    
    # Esempio 1: Outliers nelle vendite
    explainer.suggerisci_azioni(
        "vendite_negozio.csv",
        "Quantita",
        salva_output="ai_suggerimenti_vendite.txt"
    )
    
    # Esempio 2: Outliers nelle temperature
    explainer.suggerisci_azioni(
        "temperature.csv",
        "Temperatura",
        salva_output="ai_suggerimenti_temperatura.txt"
    )
    
    print("\n" + "="*70)
    print(" "*20 + "TUTTI I TEST COMPLETATI!")
    print("="*70)
    print("\n✅ 6 esempi di output generati (2 per ogni opzione)")
    print("✅ File salvati con le risposte AI")
    print()

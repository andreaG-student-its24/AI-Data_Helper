"""
Funzione 3: Trova Valori Strani (Outliers)
Identifica valori troppo alti o bassi (outliers)
Lista i valori sospetti e spiega perché sono strani
"""

import pandas as pd
import numpy as np


def trova_valori_strani(file_csv, nome_output):
    """
    Identifica gli outliers in un dataset usando il metodo IQR (Interquartile Range).
    
    Args:
        file_csv (str): Percorso del file CSV da analizzare
        nome_output (str): Nome del file di testo dove salvare i risultati
    """
    # Carica i dati
    df = pd.read_csv(file_csv)
    
    print(f"\n{'='*60}")
    print(f"ANALISI OUTLIERS - {file_csv}")
    print(f"{'='*60}\n")
    
    # Prepara il report
    report = []
    report.append("="*60)
    report.append(f"ANALISI VALORI STRANI (OUTLIERS) - {file_csv}")
    report.append("="*60)
    report.append("\n")
    report.append("METODO: IQR (Interquartile Range)")
    report.append("Un valore è considerato outlier se:")
    report.append("  - È inferiore a Q1 - 1.5 × IQR (outlier basso)")
    report.append("  - È superiore a Q3 + 1.5 × IQR (outlier alto)")
    report.append("\n")
    
    # Analizza ogni colonna numerica
    colonne_numeriche = df.select_dtypes(include=['float64', 'int64']).columns
    
    outliers_trovati = False
    
    for colonna in colonne_numeriche:
        # Rimuovi valori mancanti per l'analisi
        dati = df[colonna].dropna()
        
        if len(dati) == 0:
            continue
        
        # Calcola quartili e IQR
        Q1 = dati.quantile(0.25)
        Q3 = dati.quantile(0.75)
        IQR = Q3 - Q1
        
        # Definisci i limiti
        limite_inferiore = Q1 - 1.5 * IQR
        limite_superiore = Q3 + 1.5 * IQR
        
        # Trova gli outliers
        outliers = dati[(dati < limite_inferiore) | (dati > limite_superiore)]
        
        if len(outliers) > 0:
            outliers_trovati = True
            
            report.append(f"\n{'='*60}")
            report.append(f"COLONNA: {colonna}")
            report.append(f"{'='*60}")
            report.append(f"Valori normali: {len(dati) - len(outliers)}")
            report.append(f"Outliers trovati: {len(outliers)}")
            report.append(f"\nStatistiche:")
            report.append(f"  Q1 (25° percentile): {Q1:.2f}")
            report.append(f"  Q3 (75° percentile): {Q3:.2f}")
            report.append(f"  IQR (Q3 - Q1): {IQR:.2f}")
            report.append(f"  Limite inferiore: {limite_inferiore:.2f}")
            report.append(f"  Limite superiore: {limite_superiore:.2f}")
            report.append(f"\nValori sospetti identificati:")
            
            print(f"Colonna '{colonna}': {len(outliers)} outliers trovati")
            
            # Lista gli outliers con spiegazione
            for idx, valore in outliers.items():
                riga = idx + 1  # +1 perché le righe nel CSV partono da 1 (considerando l'header)
                
                if valore < limite_inferiore:
                    motivo = f"troppo BASSO (< {limite_inferiore:.2f})"
                    deviazione = limite_inferiore - valore
                else:
                    motivo = f"troppo ALTO (> {limite_superiore:.2f})"
                    deviazione = valore - limite_superiore
                
                report.append(f"  - Riga {riga}: {valore:.2f} → {motivo}")
                report.append(f"    Deviazione dal limite: {deviazione:.2f}")
                
                # Aggiungi contesto dalla riga originale
                if 'Data' in df.columns:
                    data = df.loc[idx, 'Data']
                    report.append(f"    Data: {data}")
                
                # Aggiungi altre info rilevanti
                altre_colonne = [col for col in df.columns if col != colonna and col != 'Data']
                for col in altre_colonne[:2]:  # Mostra max 2 colonne aggiuntive
                    valore_col = df.loc[idx, col]
                    if pd.notna(valore_col):
                        report.append(f"    {col}: {valore_col}")
                
                report.append("")
            
            # Spiegazione del perché sono strani
            report.append(f"PERCHÉ QUESTI VALORI SONO STRANI:")
            media = dati.mean()
            std = dati.std()
            report.append(f"  - La media dei valori normali è {media:.2f}")
            report.append(f"  - La deviazione standard è {std:.2f}")
            report.append(f"  - Gli outliers si discostano significativamente")
            report.append(f"  - Potrebbero essere errori di inserimento dati o eventi eccezionali")
            
            # Calcola quanto gli outliers sono distanti dalla media in termini di deviazioni standard
            for idx, valore in outliers.items():
                z_score = abs((valore - media) / std) if std > 0 else 0
                report.append(f"  - Valore {valore:.2f}: {z_score:.2f} deviazioni standard dalla media")
    
    if not outliers_trovati:
        report.append("\n✓ Nessun outlier rilevato in questo dataset!")
        report.append("Tutti i valori rientrano nei limiti normali.")
        print("✓ Nessun outlier rilevato")
    
    # Salva il report
    with open(nome_output, 'w', encoding='utf-8') as f:
        f.write('\n'.join(report))
    
    print(f"✓ Report salvato in: {nome_output}\n")


if __name__ == "__main__":
    print("\n" + "="*60)
    print("TEST FUNZIONE TROVA VALORI STRANI")
    print("="*60)
    
    # Analisi outliers dataset vendite
    trova_valori_strani("vendite_negozio.csv", "outliers_vendite.txt")
    
    # Analisi outliers dataset temperature
    trova_valori_strani("temperature.csv", "outliers_temperature.txt")
    
    print("\n✓ Analisi outliers completata!\n")

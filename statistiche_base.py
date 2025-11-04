"""
Funzione 1: Statistiche Base
Calcola media, massimo, minimo e conta dati mancanti
Salva i risultati in un file di testo
"""

import pandas as pd


def statistiche_base(file_csv, nome_output):
    """
    Analizza un dataset CSV e calcola statistiche di base.
    
    Args:
        file_csv (str): Percorso del file CSV da analizzare
        nome_output (str): Nome del file di testo dove salvare i risultati
    """
    # Carica i dati
    df = pd.read_csv(file_csv)
    
    print(f"\n{'='*60}")
    print(f"ANALISI DATASET: {file_csv}")
    print(f"{'='*60}\n")
    
    # Visualizza prime 5 righe
    print("Prime 5 righe del dataset:")
    print(df.head())
    print("\n")
    
    # Prepara il report
    report = []
    report.append("="*60)
    report.append(f"STATISTICHE BASE - {file_csv}")
    report.append("="*60)
    report.append("\n")
    
    # Informazioni generali
    report.append(f"Numero di righe: {len(df)}")
    report.append(f"Numero di colonne: {len(df.columns)}")
    report.append(f"Colonne: {', '.join(df.columns)}")
    report.append("\n")
    
    # Analizza ogni colonna numerica
    colonne_numeriche = df.select_dtypes(include=['float64', 'int64']).columns
    
    for colonna in colonne_numeriche:
        report.append(f"\n{'='*60}")
        report.append(f"COLONNA: {colonna}")
        report.append(f"{'='*60}")
        
        # Calcola statistiche
        media = df[colonna].mean()
        massimo = df[colonna].max()
        minimo = df[colonna].min()
        mancanti = df[colonna].isna().sum()
        
        report.append(f"Media: {media:.2f}")
        report.append(f"Massimo: {massimo}")
        report.append(f"Minimo: {minimo}")
        report.append(f"Dati mancanti: {mancanti}")
        
        print(f"Statistiche per '{colonna}':")
        print(f"  Media: {media:.2f}")
        print(f"  Massimo: {massimo}")
        print(f"  Minimo: {minimo}")
        print(f"  Dati mancanti: {mancanti}")
        print()
    
    # Conta tutti i dati mancanti nel dataset
    totale_mancanti = df.isna().sum().sum()
    report.append(f"\n{'='*60}")
    report.append(f"RIEPILOGO DATI MANCANTI")
    report.append(f"{'='*60}")
    report.append(f"Totale dati mancanti nel dataset: {totale_mancanti}")
    
    for colonna in df.columns:
        mancanti_col = df[colonna].isna().sum()
        if mancanti_col > 0:
            report.append(f"  - {colonna}: {mancanti_col} valori mancanti")
    
    # Salva il report
    with open(nome_output, 'w', encoding='utf-8') as f:
        f.write('\n'.join(report))
    
    print(f"\n✓ Report salvato in: {nome_output}\n")
    
    return df


if __name__ == "__main__":
    # Test della funzione con i due dataset
    print("\n" + "="*60)
    print("TEST FUNZIONE STATISTICHE BASE")
    print("="*60)
    
    # Analisi dataset vendite
    statistiche_base("vendite_negozio.csv", "statistiche_vendite.txt")
    
    # Analisi dataset temperature
    statistiche_base("temperature.csv", "statistiche_temperature.txt")

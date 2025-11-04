"""
Script Principale - AI Data Helper
Esegue tutte e tre le funzioni di analisi dati
"""

from statistiche_base import statistiche_base
from grafico_automatico import grafico_automatico
from trova_valori_strani import trova_valori_strani


def main():
    """
    Esegue l'analisi completa sui dataset
    """
    print("\n" + "="*70)
    print(" "*20 + "AI DATA HELPER")
    print(" "*15 + "Analisi Automatica dei Dati")
    print("="*70)
    
    datasets = [
        ("vendite_negozio.csv", "Vendite Negozio"),
        ("temperature.csv", "Temperature")
    ]
    
    for file_csv, nome in datasets:
        print(f"\n\n{'#'*70}")
        print(f"  ANALISI DATASET: {nome}")
        print(f"{'#'*70}\n")
        
        # 1. Statistiche Base
        print(f"\n[1/3] Calcolo statistiche base...")
        nome_stat = f"statistiche_{file_csv.replace('.csv', '.txt')}"
        statistiche_base(file_csv, nome_stat)
        
        # 2. Outliers
        print(f"\n[2/3] Ricerca valori strani (outliers)...")
        nome_outliers = f"outliers_{file_csv.replace('.csv', '.txt')}"
        trova_valori_strani(file_csv, nome_outliers)
        
        # 3. Grafici
        print(f"\n[3/3] Creazione grafici...")
        if "vendite" in file_csv:
            grafico_automatico(
                file_csv, "Data", "Totale", 
                tipo_grafico='linee',
                nome_output=f"grafico_{nome.lower().replace(' ', '_')}_totale.png",
                titolo=f"Andamento Vendite Totali"
            )
        elif "temperature" in file_csv:
            grafico_automatico(
                file_csv, "Data", "Temperatura", 
                tipo_grafico='linee',
                nome_output=f"grafico_{nome.lower().replace(' ', '_')}.png",
                titolo=f"Andamento Temperature"
            )
        
        print(f"\n✓ Analisi di '{nome}' completata!")
    
    print("\n" + "="*70)
    print(" "*15 + "ANALISI COMPLETATA CON SUCCESSO!")
    print("="*70)
    print("\nFile generati:")
    print("  📊 statistiche_vendite_negozio.txt")
    print("  📊 statistiche_temperature.txt")
    print("  🔍 outliers_vendite_negozio.txt")
    print("  🔍 outliers_temperature.txt")
    print("  📈 grafico_vendite_negozio_totale.png")
    print("  📈 grafico_temperature.png")
    print("\n")


if __name__ == "__main__":
    main()

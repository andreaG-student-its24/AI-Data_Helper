"""
Funzione 2: Grafico Automatico
Crea grafici a barre o linee con colori e titolo chiaro
Salva l'immagine in formato PNG
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


def grafico_automatico(file_csv, colonna_x, colonna_y, tipo_grafico='barre', nome_output='grafico.png', titolo=None):
    """
    Crea un grafico automatico dai dati CSV.
    
    Args:
        file_csv (str): Percorso del file CSV da analizzare
        colonna_x (str): Nome della colonna per l'asse X
        colonna_y (str): Nome della colonna per l'asse Y
        tipo_grafico (str): Tipo di grafico ('barre' o 'linee')
        nome_output (str): Nome del file PNG di output
        titolo (str): Titolo del grafico (opzionale)
    """
    # Carica i dati
    df = pd.read_csv(file_csv)
    
    # Rimuovi eventuali valori mancanti nelle colonne selezionate
    df_clean = df[[colonna_x, colonna_y]].dropna()
    
    # Configura lo stile
    sns.set_style("whitegrid")
    plt.figure(figsize=(12, 6))
    
    # Genera il titolo se non fornito
    if titolo is None:
        titolo = f"{colonna_y} per {colonna_x}"
    
    if tipo_grafico == 'barre':
        # Grafico a barre con colori
        colors = plt.cm.viridis(range(len(df_clean)))
        plt.bar(range(len(df_clean)), df_clean[colonna_y], color=colors, alpha=0.8, edgecolor='black')
        
        # Etichette asse X
        if len(df_clean) <= 30:
            plt.xticks(range(len(df_clean)), df_clean[colonna_x], rotation=45, ha='right')
        else:
            # Se ci sono troppi dati, mostra solo alcuni tick
            step = len(df_clean) // 10
            ticks = range(0, len(df_clean), step)
            plt.xticks(ticks, df_clean[colonna_x].iloc[list(ticks)], rotation=45, ha='right')
        
    elif tipo_grafico == 'linee':
        # Grafico a linee
        plt.plot(range(len(df_clean)), df_clean[colonna_y], 
                marker='o', linewidth=2, markersize=6, 
                color='#2E86AB', markerfacecolor='#A23B72')
        
        # Etichette asse X
        if len(df_clean) <= 30:
            plt.xticks(range(len(df_clean)), df_clean[colonna_x], rotation=45, ha='right')
        else:
            step = len(df_clean) // 10
            ticks = range(0, len(df_clean), step)
            plt.xticks(ticks, df_clean[colonna_x].iloc[list(ticks)], rotation=45, ha='right')
    
    # Personalizzazione
    plt.title(titolo, fontsize=16, fontweight='bold', pad=20)
    plt.xlabel(colonna_x, fontsize=12, fontweight='bold')
    plt.ylabel(colonna_y, fontsize=12, fontweight='bold')
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    
    # Salva il grafico
    plt.savefig(nome_output, dpi=300, bbox_inches='tight')
    print(f"✓ Grafico salvato in: {nome_output}")
    
    plt.close()


if __name__ == "__main__":
    print("\n" + "="*60)
    print("TEST FUNZIONE GRAFICO AUTOMATICO")
    print("="*60 + "\n")
    
    # Grafici per dataset vendite
    print("Creazione grafici per vendite_negozio.csv...")
    grafico_automatico(
        "vendite_negozio.csv", 
        "Data", 
        "Totale", 
        tipo_grafico='linee',
        nome_output="grafico_vendite_totale.png",
        titolo="Andamento Vendite Totali nel Tempo"
    )
    
    grafico_automatico(
        "vendite_negozio.csv", 
        "Prodotto", 
        "Quantita", 
        tipo_grafico='barre',
        nome_output="grafico_vendite_quantita.png",
        titolo="Quantità Vendute per Prodotto"
    )
    
    # Grafici per dataset temperature
    print("Creazione grafici per temperature.csv...")
    grafico_automatico(
        "temperature.csv", 
        "Data", 
        "Temperatura", 
        tipo_grafico='linee',
        nome_output="grafico_temperature.png",
        titolo="Andamento Temperature nel Tempo"
    )
    
    print("\n✓ Tutti i grafici sono stati creati con successo!\n")

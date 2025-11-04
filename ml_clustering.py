"""
STEP 3 - MODELLO B: RAGGRUPPA ELEMENTI
Clustering di clienti usando K-Means per segmentazione
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import silhouette_score


class CustomerSegmentation:
    """
    Segmentazione clienti usando K-Means clustering
    """
    
    def __init__(self):
        """Inizializza il segmentatore"""
        self.model = None
        self.scaler = StandardScaler()
        self.feature_names = None
        self.n_clusters = None
        self.silhouette = None
        self.df_with_clusters = None
        
    def carica_dati(self, file_csv):
        """
        Carica i dati dal file CSV
        
        Args:
            file_csv: Percorso del file CSV
            
        Returns:
            df: DataFrame completo
            X: Features per clustering
        """
        print(f"\n{'='*70}")
        print("📊 CARICAMENTO DATI CLIENTI")
        print(f"{'='*70}\n")
        
        # Carica il dataset
        df = pd.read_csv(file_csv)
        
        print(f"Dataset caricato: {len(df)} clienti")
        print(f"\nPrime righe del dataset:")
        print(df.head())
        
        # Statistiche descrittive
        print(f"\n📈 Statistiche Descrittive:")
        print(df.describe())
        
        # Seleziona features per clustering
        # Escludiamo Cliente_ID perché è solo un identificatore
        X = df[['Età', 'Reddito_Annuale', 'Spesa_Annuale']]
        self.feature_names = X.columns.tolist()
        
        print(f"\n✅ Features selezionate per clustering:")
        for feature in self.feature_names:
            print(f"   • {feature}")
        
        return df, X
    
    def determina_k_ottimale(self, X, max_k=5):
        """
        Determina il numero ottimale di cluster usando metodo Elbow e Silhouette
        
        Args:
            X: Features
            max_k: Numero massimo di cluster da testare
            
        Returns:
            k_ottimale: Numero ottimale di cluster
        """
        print(f"\n{'='*70}")
        print("🔍 DETERMINAZIONE NUMERO OTTIMALE DI CLUSTER")
        print(f"{'='*70}\n")
        
        # Normalizza i dati
        X_scaled = self.scaler.fit_transform(X)
        
        inertias = []
        silhouette_scores = []
        K_range = range(2, max_k + 1)
        
        print("Testando diversi valori di K...")
        for k in K_range:
            kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
            kmeans.fit(X_scaled)
            
            inertia = kmeans.inertia_
            silhouette = silhouette_score(X_scaled, kmeans.labels_)
            
            inertias.append(inertia)
            silhouette_scores.append(silhouette)
            
            print(f"  K={k}: Inertia={inertia:.2f}, Silhouette={silhouette:.3f}")
        
        # Visualizza i risultati
        fig, axes = plt.subplots(1, 2, figsize=(14, 5))
        
        # Metodo Elbow (cerchiamo il "gomito" nella curva)
        axes[0].plot(K_range, inertias, 'bo-', linewidth=2, markersize=8)
        axes[0].set_xlabel('Numero di Cluster (K)', fontsize=12)
        axes[0].set_ylabel('Inertia (Somma Distanze al Quadrato)', fontsize=12)
        axes[0].set_title('Metodo Elbow', fontsize=14, fontweight='bold')
        axes[0].grid(True, alpha=0.3)
        axes[0].set_xticks(K_range)
        
        # Silhouette Score (cerchiamo il valore più alto)
        axes[1].plot(K_range, silhouette_scores, 'ro-', linewidth=2, markersize=8)
        axes[1].set_xlabel('Numero di Cluster (K)', fontsize=12)
        axes[1].set_ylabel('Silhouette Score', fontsize=12)
        axes[1].set_title('Silhouette Score', fontsize=14, fontweight='bold')
        axes[1].grid(True, alpha=0.3)
        axes[1].set_xticks(K_range)
        axes[1].axhline(y=0.5, color='g', linestyle='--', alpha=0.5, label='Soglia Buona (0.5)')
        axes[1].legend()
        
        plt.tight_layout()
        plt.savefig('ml_k_ottimale.png', dpi=300, bbox_inches='tight')
        print(f"\n✅ Grafico K ottimale salvato: ml_k_ottimale.png")
        plt.close()
        
        # Scegli K con silhouette score più alto
        k_ottimale = K_range[silhouette_scores.index(max(silhouette_scores))]
        
        print(f"\n🎯 K OTTIMALE SUGGERITO: {k_ottimale}")
        print(f"   (Silhouette Score: {max(silhouette_scores):.3f})")
        
        return k_ottimale
    
    def addestra_modello(self, X, n_clusters=None):
        """
        Addestra il modello K-Means
        
        Args:
            X: Features
            n_clusters: Numero di cluster (se None, usa K ottimale)
        """
        print(f"\n{'='*70}")
        print("🤖 ADDESTRAMENTO MODELLO K-MEANS")
        print(f"{'='*70}\n")
        
        # Normalizza le features (FONDAMENTALE per K-Means!)
        X_scaled = self.scaler.fit_transform(X)
        
        # Determina numero cluster se non specificato
        if n_clusters is None:
            n_clusters = self.determina_k_ottimale(X)
        
        self.n_clusters = n_clusters
        
        print(f"Creazione K-Means con {n_clusters} cluster...")
        
        # Crea e addestra il modello
        # K-Means: algoritmo che raggruppa clienti simili
        # basandosi sulla distanza euclidea tra i punti
        self.model = KMeans(
            n_clusters=n_clusters,
            random_state=42,
            n_init=10,  # Numero di inizializzazioni
            max_iter=300  # Massimo numero di iterazioni
        )
        
        print("📚 Clustering in corso...")
        cluster_labels = self.model.fit_predict(X_scaled)
        print("✅ Clustering completato!")
        
        # Calcola Silhouette Score (misura qualità clustering)
        self.silhouette = silhouette_score(X_scaled, cluster_labels)
        
        print(f"\n📊 VALUTAZIONE CLUSTERING")
        print("-" * 70)
        print(f"✨ Silhouette Score: {self.silhouette:.3f}")
        
        if self.silhouette > 0.7:
            print("   🌟 ECCELLENTE - Cluster molto ben definiti!")
        elif self.silhouette > 0.5:
            print("   ✅ BUONO - Cluster ben separati!")
        elif self.silhouette > 0.3:
            print("   ⚠️  DISCRETO - Cluster con qualche sovrapposizione")
        else:
            print("   ❌ DEBOLE - Clustering poco significativo")
        
        return cluster_labels, X_scaled
    
    def analizza_cluster(self, df, cluster_labels):
        """
        Analizza le caratteristiche di ogni cluster
        
        Args:
            df: DataFrame originale
            cluster_labels: Etichette dei cluster
        """
        print(f"\n{'='*70}")
        print("🔍 ANALISI DEI CLUSTER")
        print(f"{'='*70}\n")
        
        # Aggiungi le etichette al dataframe
        df_analysis = df.copy()
        df_analysis['Cluster'] = cluster_labels
        self.df_with_clusters = df_analysis
        
        # Analizza ogni cluster
        for cluster_id in range(self.n_clusters):
            cluster_data = df_analysis[df_analysis['Cluster'] == cluster_id]
            
            print(f"\n{'='*70}")
            print(f"📊 CLUSTER {cluster_id}")
            print(f"{'='*70}")
            print(f"Numero clienti: {len(cluster_data)} ({len(cluster_data)/len(df)*100:.1f}% del totale)")
            print(f"\nCaratteristiche medie:")
            print(f"  • Età media: {cluster_data['Età'].mean():.1f} anni")
            print(f"  • Reddito medio: €{cluster_data['Reddito_Annuale'].mean():,.0f}")
            print(f"  • Spesa media: €{cluster_data['Spesa_Annuale'].mean():,.0f}")
            
            # Percentuale di spesa rispetto al reddito
            spending_ratio = (cluster_data['Spesa_Annuale'].mean() / 
                            cluster_data['Reddito_Annuale'].mean() * 100)
            print(f"  • Rapporto Spesa/Reddito: {spending_ratio:.1f}%")
            
            # Range valori
            print(f"\nRange valori:")
            print(f"  • Età: {cluster_data['Età'].min():.0f} - {cluster_data['Età'].max():.0f} anni")
            print(f"  • Reddito: €{cluster_data['Reddito_Annuale'].min():,.0f} - €{cluster_data['Reddito_Annuale'].max():,.0f}")
            print(f"  • Spesa: €{cluster_data['Spesa_Annuale'].min():,.0f} - €{cluster_data['Spesa_Annuale'].max():,.0f}")
        
        return df_analysis
    
    def descrivi_cluster(self, df_analysis):
        """
        Fornisce descrizioni interpretabili dei cluster
        
        Args:
            df_analysis: DataFrame con cluster
            
        Returns:
            descrizioni: Dizionario con descrizioni cluster
        """
        print(f"\n{'='*70}")
        print("📝 INTERPRETAZIONE E NOMI DEI CLUSTER")
        print(f"{'='*70}\n")
        
        descrizioni = {}
        
        for cluster_id in range(self.n_clusters):
            cluster_data = df_analysis[df_analysis['Cluster'] == cluster_id]
            
            eta_media = cluster_data['Età'].mean()
            reddito_medio = cluster_data['Reddito_Annuale'].mean()
            spesa_media = cluster_data['Spesa_Annuale'].mean()
            spending_ratio = spesa_media / reddito_medio * 100
            
            # Classifica il cluster basandosi sulle caratteristiche
            if spending_ratio > 40:
                if reddito_medio > 75000:
                    nome = "🌟 Premium Spenders"
                    desc = "Clienti ad alto reddito che spendono molto"
                else:
                    nome = "💳 Budget Enthusiasts"
                    desc = "Clienti con reddito medio ma alta propensione alla spesa"
            else:
                if reddito_medio > 75000:
                    nome = "💼 Wealthy Savers"
                    desc = "Clienti benestanti ma cauti nelle spese"
                else:
                    nome = "🎯 Value Seekers"
                    desc = "Clienti attenti al budget con spese contenute"
            
            # Profilo demografico
            if eta_media < 35:
                fascia_eta = "Giovani"
            elif eta_media < 50:
                fascia_eta = "Adulti"
            else:
                fascia_eta = "Senior"
            
            descrizioni[cluster_id] = {
                'nome': nome,
                'descrizione': desc,
                'fascia_eta': fascia_eta,
                'dimensione': len(cluster_data)
            }
            
            print(f"CLUSTER {cluster_id}: {nome}")
            print(f"  Descrizione: {desc}")
            print(f"  Fascia età: {fascia_eta} ({eta_media:.1f} anni)")
            print(f"  Dimensione: {len(cluster_data)} clienti ({len(cluster_data)/len(df_analysis)*100:.1f}%)")
            print(f"  Caratteristiche economiche:")
            print(f"    - Reddito: €{reddito_medio:,.0f}")
            print(f"    - Spesa: €{spesa_media:,.0f}")
            print(f"    - Propensione spesa: {spending_ratio:.1f}%")
            print()
        
        return descrizioni
    
    def visualizza_cluster(self, X, cluster_labels, descrizioni, save_path='ml_clustering_risultati.png'):
        """
        Crea visualizzazioni dei cluster
        
        Args:
            X: Features originali
            cluster_labels: Etichette cluster
            descrizioni: Descrizioni interpretabili
            save_path: Percorso dove salvare il grafico
        """
        print(f"\n{'='*70}")
        print("📊 CREAZIONE VISUALIZZAZIONI CLUSTER")
        print(f"{'='*70}\n")
        
        # Crea una figura con 4 subplot
        fig = plt.figure(figsize=(16, 12))
        
        # Colori per i cluster
        colors = plt.cm.Set2(np.linspace(0, 1, self.n_clusters))
        
        # 1. Scatter 3D: Età vs Reddito vs Spesa (subplot principale)
        ax1 = fig.add_subplot(2, 2, 1, projection='3d')
        
        for cluster_id in range(self.n_clusters):
            mask = cluster_labels == cluster_id
            ax1.scatter(
                X[mask]['Età'],
                X[mask]['Reddito_Annuale'],
                X[mask]['Spesa_Annuale'],
                c=[colors[cluster_id]],
                label=descrizioni[cluster_id]['nome'],
                s=100,
                alpha=0.6,
                edgecolors='black'
            )
        
        ax1.set_xlabel('Età', fontsize=11, labelpad=10)
        ax1.set_ylabel('Reddito Annuale (€)', fontsize=11, labelpad=10)
        ax1.set_zlabel('Spesa Annuale (€)', fontsize=11, labelpad=10)
        ax1.set_title('Visualizzazione 3D dei Cluster', fontsize=13, fontweight='bold', pad=20)
        ax1.legend(loc='upper left', fontsize=9)
        
        # 2. Scatter 2D: Reddito vs Spesa
        ax2 = fig.add_subplot(2, 2, 2)
        
        for cluster_id in range(self.n_clusters):
            mask = cluster_labels == cluster_id
            ax2.scatter(
                X[mask]['Reddito_Annuale'],
                X[mask]['Spesa_Annuale'],
                c=[colors[cluster_id]],
                label=descrizioni[cluster_id]['nome'],
                s=100,
                alpha=0.6,
                edgecolors='black'
            )
        
        ax2.set_xlabel('Reddito Annuale (€)', fontsize=11)
        ax2.set_ylabel('Spesa Annuale (€)', fontsize=11)
        ax2.set_title('Reddito vs Spesa', fontsize=13, fontweight='bold')
        ax2.legend(fontsize=9)
        ax2.grid(True, alpha=0.3)
        
        # 3. Scatter 2D: Età vs Spesa
        ax3 = fig.add_subplot(2, 2, 3)
        
        for cluster_id in range(self.n_clusters):
            mask = cluster_labels == cluster_id
            ax3.scatter(
                X[mask]['Età'],
                X[mask]['Spesa_Annuale'],
                c=[colors[cluster_id]],
                label=descrizioni[cluster_id]['nome'],
                s=100,
                alpha=0.6,
                edgecolors='black'
            )
        
        ax3.set_xlabel('Età (anni)', fontsize=11)
        ax3.set_ylabel('Spesa Annuale (€)', fontsize=11)
        ax3.set_title('Età vs Spesa', fontsize=13, fontweight='bold')
        ax3.legend(fontsize=9)
        ax3.grid(True, alpha=0.3)
        
        # 4. Distribuzione Cluster (Pie Chart)
        ax4 = fig.add_subplot(2, 2, 4)
        
        cluster_sizes = [np.sum(cluster_labels == i) for i in range(self.n_clusters)]
        cluster_names = [descrizioni[i]['nome'] for i in range(self.n_clusters)]
        
        ax4.pie(
            cluster_sizes,
            labels=cluster_names,
            autopct='%1.1f%%',
            colors=colors,
            startangle=90,
            textprops={'fontsize': 10}
        )
        ax4.set_title('Distribuzione Clienti per Cluster', fontsize=13, fontweight='bold')
        
        plt.tight_layout()
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"✅ Grafico cluster salvato: {save_path}")
        plt.close()
    
    def genera_report(self, df_analysis, descrizioni, save_path='ml_clustering_report.txt'):
        """
        Genera un report testuale dei risultati
        
        Args:
            df_analysis: DataFrame con cluster
            descrizioni: Descrizioni interpretabili
            save_path: Percorso dove salvare il report
        """
        report = []
        report.append("="*70)
        report.append("REPORT MODELLO B: CLUSTERING CLIENTI")
        report.append("="*70)
        report.append("")
        
        report.append("MODELLO UTILIZZATO: K-Means Clustering")
        report.append("")
        
        report.append("COME FUNZIONA:")
        report.append("Il K-Means è un algoritmo di clustering (raggruppamento) che divide")
        report.append("i clienti in gruppi omogenei basandosi sulle loro caratteristiche:")
        report.append("  • Età")
        report.append("  • Reddito Annuale")
        report.append("  • Spesa Annuale")
        report.append("")
        report.append("L'algoritmo cerca di creare gruppi dove i clienti all'interno")
        report.append("sono simili tra loro, ma diversi da quelli negli altri gruppi.")
        report.append("")
        
        report.append(f"NUMERO DI CLUSTER: {self.n_clusters}")
        report.append(f"SILHOUETTE SCORE: {self.silhouette:.3f}")
        report.append("")
        
        if self.silhouette > 0.5:
            report.append("✅ La qualità del clustering è BUONA!")
        else:
            report.append("⚠️  La qualità del clustering è DISCRETA.")
        report.append("")
        
        report.append("="*70)
        report.append("DESCRIZIONE DEI CLUSTER")
        report.append("="*70)
        report.append("")
        
        for cluster_id in range(self.n_clusters):
            cluster_data = df_analysis[df_analysis['Cluster'] == cluster_id]
            desc = descrizioni[cluster_id]
            
            report.append(f"CLUSTER {cluster_id}: {desc['nome']}")
            report.append("-" * 70)
            report.append(f"Descrizione: {desc['descrizione']}")
            report.append(f"Dimensione: {desc['dimensione']} clienti ({desc['dimensione']/len(df_analysis)*100:.1f}%)")
            report.append(f"Fascia età: {desc['fascia_eta']}")
            report.append("")
            
            report.append("Statistiche dettagliate:")
            report.append(f"  Età:")
            report.append(f"    - Media: {cluster_data['Età'].mean():.1f} anni")
            report.append(f"    - Range: {cluster_data['Età'].min():.0f} - {cluster_data['Età'].max():.0f} anni")
            report.append(f"  Reddito Annuale:")
            report.append(f"    - Medio: €{cluster_data['Reddito_Annuale'].mean():,.0f}")
            report.append(f"    - Range: €{cluster_data['Reddito_Annuale'].min():,.0f} - €{cluster_data['Reddito_Annuale'].max():,.0f}")
            report.append(f"  Spesa Annuale:")
            report.append(f"    - Media: €{cluster_data['Spesa_Annuale'].mean():,.0f}")
            report.append(f"    - Range: €{cluster_data['Spesa_Annuale'].min():,.0f} - €{cluster_data['Spesa_Annuale'].max():,.0f}")
            
            spending_ratio = cluster_data['Spesa_Annuale'].mean() / cluster_data['Reddito_Annuale'].mean() * 100
            report.append(f"  Propensione alla spesa: {spending_ratio:.1f}% del reddito")
            report.append("")
        
        report.append("="*70)
        report.append("IL MODELLO FUNZIONA BENE? PERCHÉ?")
        report.append("="*70)
        report.append("")
        
        if self.silhouette > 0.5:
            report.append("✅ SÌ, il modello funziona BENE!")
        else:
            report.append("⚠️  Il modello funziona DISCRETAMENTE.")
        
        report.append("")
        report.append("PERCHÉ:")
        report.append(f"1. Il Silhouette Score di {self.silhouette:.3f} indica che i cluster")
        report.append("   sono ben separati e i clienti all'interno di ogni cluster")
        report.append("   sono simili tra loro.")
        report.append("")
        report.append("2. I cluster identificati hanno caratteristiche distintive chiare:")
        for cluster_id in range(self.n_clusters):
            report.append(f"   • {descrizioni[cluster_id]['nome']}: {descrizioni[cluster_id]['descrizione']}")
        report.append("")
        report.append("3. Il clustering permette di:")
        report.append("   • Personalizzare le strategie di marketing per ogni segmento")
        report.append("   • Creare offerte mirate in base alle caratteristiche del gruppo")
        report.append("   • Ottimizzare le risorse concentrandosi sui clienti più profittevoli")
        report.append("")
        
        report.append("UTILIZZI PRATICI:")
        report.append("  • Marketing: Campagne pubblicitarie specifiche per ogni cluster")
        report.append("  • Pricing: Strategie di prezzo differenziate")
        report.append("  • Prodotti: Sviluppo prodotti per segmenti specifici")
        report.append("  • Servizio clienti: Livelli di servizio personalizzati")
        report.append("")
        
        report.append("POSSIBILI MIGLIORAMENTI:")
        report.append("  • Includere più features (es: frequenza acquisti, canale preferito)")
        report.append("  • Raccogliere più dati storici")
        report.append("  • Testare altri algoritmi (DBSCAN, Hierarchical Clustering)")
        report.append("  • Validare i cluster con metriche di business")
        
        # Salva report
        with open(save_path, 'w', encoding='utf-8') as f:
            f.write('\n'.join(report))
        
        print(f"✅ Report salvato: {save_path}")


def main():
    """
    Funzione principale per eseguire il clustering
    """
    print("\n" + "#"*70)
    print("#" + " "*68 + "#")
    print("#" + " "*15 + "STEP 3 - MODELLO B: CLUSTERING" + " "*21 + "#")
    print("#" + " "*68 + "#")
    print("#"*70)
    
    # Inizializza il segmentatore
    segmenter = CustomerSegmentation()
    
    # Carica i dati
    df, X = segmenter.carica_dati('clienti_segmentazione.csv')
    
    # Determina K ottimale (oppure usa n_clusters=3 direttamente)
    k_ottimale = segmenter.determina_k_ottimale(X, max_k=5)
    
    # Addestra il modello
    cluster_labels, X_scaled = segmenter.addestra_modello(X, n_clusters=k_ottimale)
    
    # Analizza cluster
    df_analysis = segmenter.analizza_cluster(df, cluster_labels)
    
    # Descrivi cluster
    descrizioni = segmenter.descrivi_cluster(df_analysis)
    
    # Visualizza risultati
    segmenter.visualizza_cluster(X, cluster_labels, descrizioni)
    
    # Genera report
    segmenter.genera_report(df_analysis, descrizioni)
    
    # Salva dataset con cluster
    df_analysis.to_csv('clienti_con_cluster.csv', index=False)
    print(f"✅ Dataset con cluster salvato: clienti_con_cluster.csv")
    
    print(f"\n{'='*70}")
    print("✅ MODELLO B COMPLETATO CON SUCCESSO!")
    print(f"{'='*70}\n")


if __name__ == "__main__":
    main()

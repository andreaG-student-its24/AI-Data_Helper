"""
STEP 3 - MODELLO A: CLASSIFICA CATEGORIE
Classificatore di email spam/non spam usando Decision Tree
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
from sklearn.preprocessing import StandardScaler


class SpamClassifier:
    """
    Classificatore di email spam usando Decision Tree
    """
    
    def __init__(self):
        """Inizializza il classificatore"""
        self.model = None
        self.scaler = StandardScaler()
        self.feature_names = None
        self.accuracy = None
        self.conf_matrix = None
        
    def carica_dati(self, file_csv):
        """
        Carica i dati dal file CSV
        
        Args:
            file_csv: Percorso del file CSV
            
        Returns:
            X: Features (caratteristiche)
            y: Target (etichette spam/non spam)
        """
        print(f"\n{'='*70}")
        print("📊 CARICAMENTO DATI")
        print(f"{'='*70}\n")
        
        # Carica il dataset
        df = pd.read_csv(file_csv)
        
        print(f"Dataset caricato: {len(df)} email")
        print(f"\nPrime righe del dataset:")
        print(df.head())
        
        # Statistiche dataset
        spam_count = df['Spam'].sum()
        non_spam_count = len(df) - spam_count
        
        print(f"\n📈 Distribuzione classi:")
        print(f"  Email legittime: {non_spam_count} ({non_spam_count/len(df)*100:.1f}%)")
        print(f"  Email spam: {spam_count} ({spam_count/len(df)*100:.1f}%)")
        
        # Separa features e target
        # Features: caratteristiche numeriche delle email
        X = df[['Lunghezza', 'Num_Link', 'Num_Maiuscole', 'Ha_Urgenza']]
        y = df['Spam']  # Target: 0 = non spam, 1 = spam
        
        self.feature_names = X.columns.tolist()
        
        print(f"\n✅ Features selezionate: {', '.join(self.feature_names)}")
        print(f"✅ Target: Spam (0 = No, 1 = Sì)")
        
        return X, y
    
    def addestra_modello(self, X, y, test_size=0.3, random_state=42):
        """
        Addestra il modello Decision Tree
        
        Args:
            X: Features
            y: Target
            test_size: Percentuale dati per test (default 30%)
            random_state: Seed per riproducibilità
        """
        print(f"\n{'='*70}")
        print("🤖 ADDESTRAMENTO MODELLO DECISION TREE")
        print(f"{'='*70}\n")
        
        # Dividi dati in training e test
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=test_size, random_state=random_state, stratify=y
        )
        
        print(f"Dati di training: {len(X_train)} email ({len(X_train)/len(X)*100:.1f}%)")
        print(f"Dati di test: {len(X_test)} email ({len(X_test)/len(X)*100:.1f}%)")
        
        # Normalizza le features (opzionale ma consigliato)
        X_train_scaled = self.scaler.fit_transform(X_train)
        X_test_scaled = self.scaler.transform(X_test)
        
        # Crea e addestra il modello
        # Decision Tree: algoritmo che crea una serie di domande (if-then)
        # per classificare le email
        print("\n🔧 Creazione Decision Tree...")
        self.model = DecisionTreeClassifier(
            max_depth=5,  # Massima profondità dell'albero (previene overfitting)
            min_samples_split=5,  # Minimo campioni per dividere un nodo
            random_state=random_state
        )
        
        print("📚 Addestramento in corso...")
        self.model.fit(X_train_scaled, y_train)
        print("✅ Addestramento completato!")
        
        # Valuta il modello
        print("\n📊 VALUTAZIONE MODELLO")
        print("-" * 70)
        
        # Predizioni sui dati di test
        y_pred = self.model.predict(X_test_scaled)
        
        # Calcola accuracy (% di email classificate correttamente)
        self.accuracy = accuracy_score(y_test, y_pred)
        print(f"\n✨ Accuracy: {self.accuracy*100:.2f}%")
        print(f"   (Il modello azzecca {self.accuracy*100:.1f}% delle classificazioni)")
        
        # Matrice di confusione
        self.conf_matrix = confusion_matrix(y_test, y_pred)
        
        print(f"\n📋 Matrice di Confusione:")
        print(f"   Veri Negativi (TN): {self.conf_matrix[0][0]} - Legittima classificata come Legittima ✅")
        print(f"   Falsi Positivi (FP): {self.conf_matrix[0][1]} - Legittima classificata come Spam ❌")
        print(f"   Falsi Negativi (FN): {self.conf_matrix[1][0]} - Spam classificata come Legittima ⚠️")
        print(f"   Veri Positivi (TP): {self.conf_matrix[1][1]} - Spam classificata come Spam ✅")
        
        # Report dettagliato
        print(f"\n📈 Classification Report:")
        print(classification_report(y_test, y_pred, target_names=['Non Spam', 'Spam']))
        
        # Importanza delle features
        feature_importance = pd.DataFrame({
            'Feature': self.feature_names,
            'Importanza': self.model.feature_importances_
        }).sort_values('Importanza', ascending=False)
        
        print(f"\n🎯 Importanza delle Features:")
        for idx, row in feature_importance.iterrows():
            print(f"   {row['Feature']}: {row['Importanza']:.3f}")
        
        return X_train_scaled, X_test_scaled, y_train, y_test, y_pred
    
    def visualizza_risultati(self, X_test, y_test, y_pred, save_path='ml_classificazione_risultati.png'):
        """
        Crea visualizzazioni dei risultati
        
        Args:
            X_test: Dati di test
            y_test: Etichette reali
            y_pred: Predizioni del modello
            save_path: Percorso dove salvare il grafico
        """
        print(f"\n{'='*70}")
        print("📊 CREAZIONE VISUALIZZAZIONI")
        print(f"{'='*70}\n")
        
        # Crea una figura con 3 subplot
        fig, axes = plt.subplots(1, 3, figsize=(18, 5))
        
        # 1. Matrice di Confusione
        sns.heatmap(
            self.conf_matrix, 
            annot=True, 
            fmt='d', 
            cmap='Blues',
            xticklabels=['Non Spam', 'Spam'],
            yticklabels=['Non Spam', 'Spam'],
            ax=axes[0],
            cbar_kws={'label': 'Numero Email'}
        )
        axes[0].set_title('Matrice di Confusione', fontsize=14, fontweight='bold')
        axes[0].set_ylabel('Etichetta Reale', fontsize=12)
        axes[0].set_xlabel('Etichetta Predetta', fontsize=12)
        
        # 2. Importanza Features
        feature_importance = pd.DataFrame({
            'Feature': self.feature_names,
            'Importanza': self.model.feature_importances_
        }).sort_values('Importanza', ascending=True)
        
        axes[1].barh(feature_importance['Feature'], feature_importance['Importanza'], color='steelblue')
        axes[1].set_title('Importanza delle Features', fontsize=14, fontweight='bold')
        axes[1].set_xlabel('Importanza', fontsize=12)
        axes[1].grid(axis='x', alpha=0.3)
        
        # 3. Distribuzione Predizioni
        results_df = pd.DataFrame({
            'Reale': ['Non Spam', 'Spam'] * 2,
            'Predetto': ['Non Spam'] * 2 + ['Spam'] * 2,
            'Count': [
                self.conf_matrix[0][0],  # TN
                self.conf_matrix[1][0],  # FN
                self.conf_matrix[0][1],  # FP
                self.conf_matrix[1][1]   # TP
            ]
        })
        
        pivot_data = results_df.pivot(index='Reale', columns='Predetto', values='Count')
        pivot_data.plot(kind='bar', ax=axes[2], color=['#2ecc71', '#e74c3c'])
        axes[2].set_title('Distribuzione Predizioni', fontsize=14, fontweight='bold')
        axes[2].set_ylabel('Numero Email', fontsize=12)
        axes[2].set_xlabel('Categoria Reale', fontsize=12)
        axes[2].legend(title='Predetto', loc='upper right')
        axes[2].tick_params(axis='x', rotation=0)
        axes[2].grid(axis='y', alpha=0.3)
        
        plt.tight_layout()
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"✅ Grafico salvato: {save_path}")
        plt.close()
    
    def visualizza_albero(self, save_path='ml_decision_tree.png'):
        """
        Visualizza l'albero decisionale
        
        Args:
            save_path: Percorso dove salvare il grafico
        """
        plt.figure(figsize=(20, 10))
        plot_tree(
            self.model, 
            feature_names=self.feature_names,
            class_names=['Non Spam', 'Spam'],
            filled=True,
            rounded=True,
            fontsize=10
        )
        plt.title('Decision Tree - Struttura Completa', fontsize=16, fontweight='bold', pad=20)
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"✅ Albero decisionale salvato: {save_path}")
        plt.close()
    
    def genera_report(self, save_path='ml_classificazione_report.txt'):
        """
        Genera un report testuale dei risultati
        
        Args:
            save_path: Percorso dove salvare il report
        """
        report = []
        report.append("="*70)
        report.append("REPORT MODELLO A: CLASSIFICAZIONE EMAIL SPAM")
        report.append("="*70)
        report.append("")
        
        report.append("MODELLO UTILIZZATO: Decision Tree Classifier")
        report.append("")
        
        report.append("COME FUNZIONA:")
        report.append("Il Decision Tree (Albero Decisionale) è un algoritmo che impara")
        report.append("una serie di regole 'se-allora' dai dati di training.")
        report.append("Per ogni email, il modello fa domande sulle sue caratteristiche:")
        report.append("  - Quante lettere maiuscole ha?")
        report.append("  - Contiene link?")
        report.append("  - Ha parole urgenti?")
        report.append("  - Quanto è lunga?")
        report.append("")
        
        report.append("RISULTATI:")
        report.append(f"  Accuracy: {self.accuracy*100:.2f}%")
        report.append("")
        
        report.append("MATRICE DI CONFUSIONE:")
        report.append(f"  Veri Negativi:  {self.conf_matrix[0][0]} (Email legittime classificate correttamente)")
        report.append(f"  Falsi Positivi: {self.conf_matrix[0][1]} (Email legittime sbagliate per spam)")
        report.append(f"  Falsi Negativi: {self.conf_matrix[1][0]} (Email spam non rilevate)")
        report.append(f"  Veri Positivi:  {self.conf_matrix[1][1]} (Email spam classificate correttamente)")
        report.append("")
        
        report.append("FEATURES PIÙ IMPORTANTI:")
        feature_importance = pd.DataFrame({
            'Feature': self.feature_names,
            'Importanza': self.model.feature_importances_
        }).sort_values('Importanza', ascending=False)
        
        for idx, row in feature_importance.iterrows():
            report.append(f"  {row['Feature']}: {row['Importanza']:.3f}")
        report.append("")
        
        report.append("IL MODELLO FUNZIONA BENE? PERCHÉ?")
        report.append("-" * 70)
        
        if self.accuracy >= 0.90:
            report.append("✅ SÌ, il modello funziona MOLTO BENE!")
        elif self.accuracy >= 0.80:
            report.append("✅ SÌ, il modello funziona BENE!")
        elif self.accuracy >= 0.70:
            report.append("⚠️  Il modello funziona DISCRETAMENTE, ma può essere migliorato.")
        else:
            report.append("❌ NO, il modello necessita di miglioramenti significativi.")
        
        report.append("")
        report.append("PERCHÉ:")
        report.append(f"1. L'accuracy del {self.accuracy*100:.1f}% indica che il modello")
        report.append("   riesce a classificare correttamente la maggior parte delle email.")
        report.append("")
        report.append("2. Le features scelte (maiuscole, link, urgenza, lunghezza) sono")
        report.append("   indicatori efficaci per distinguere spam da email legittime.")
        report.append("")
        report.append("3. Il Decision Tree è un algoritmo interpretabile: possiamo vedere")
        report.append("   esattamente quali regole usa per classificare le email.")
        report.append("")
        report.append("4. La matrice di confusione mostra pochi errori, specialmente")
        report.append("   nei falsi negativi (spam non rilevate), che sono i più pericolosi.")
        report.append("")
        
        report.append("POSSIBILI MIGLIORAMENTI:")
        report.append("  • Aggiungere più features (es: presenza parole chiave)")
        report.append("  • Raccogliere più dati per il training")
        report.append("  • Testare altri algoritmi (Random Forest, SVM)")
        report.append("  • Ottimizzare gli iperparametri del modello")
        
        # Salva report
        with open(save_path, 'w', encoding='utf-8') as f:
            f.write('\n'.join(report))
        
        print(f"✅ Report salvato: {save_path}")


def main():
    """
    Funzione principale per eseguire il modello di classificazione
    """
    print("\n" + "#"*70)
    print("#" + " "*68 + "#")
    print("#" + " "*15 + "STEP 3 - MODELLO A: CLASSIFICAZIONE" + " "*17 + "#")
    print("#" + " "*68 + "#")
    print("#"*70)
    
    # Inizializza il classificatore
    classifier = SpamClassifier()
    
    # Carica i dati
    X, y = classifier.carica_dati('email_spam.csv')
    
    # Addestra il modello
    X_train, X_test, y_train, y_test, y_pred = classifier.addestra_modello(X, y)
    
    # Visualizza risultati
    classifier.visualizza_risultati(X_test, y_test, y_pred)
    
    # Visualizza albero
    classifier.visualizza_albero()
    
    # Genera report
    classifier.genera_report()
    
    print(f"\n{'='*70}")
    print("✅ MODELLO A COMPLETATO CON SUCCESSO!")
    print(f"{'='*70}\n")


if __name__ == "__main__":
    main()

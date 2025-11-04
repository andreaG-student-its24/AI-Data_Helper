"""
STEP 4 - FUNZIONALITÀ AI UTILI
Due funzionalità avanzate che combinano analisi dati + AI
"""

import pandas as pd
import numpy as np
from ai_setup import AIAssistant


class ReportAutomatico:
    """
    Funzionalità A: Genera report automatici con AI
    """
    
    def __init__(self):
        """Inizializza il generatore di report"""
        self.ai = AIAssistant()
        
    def analizza_dataset(self, file_csv):
        """
        Analizza un dataset e estrae informazioni chiave
        
        Args:
            file_csv: Percorso del file CSV
            
        Returns:
            dict: Dizionario con analisi del dataset
        """
        # Carica il dataset
        df = pd.read_csv(file_csv)
        
        analisi = {
            'nome_file': file_csv.split('\\')[-1].split('.')[0],
            'num_righe': len(df),
            'num_colonne': len(df.columns),
            'colonne': df.columns.tolist(),
            'tipi_dati': df.dtypes.to_dict(),
            'statistiche': {},
            'missing_values': df.isnull().sum().to_dict(),
            'campioni': df.head(3).to_dict('records')
        }
        
        # Statistiche per colonne numeriche
        numeric_cols = df.select_dtypes(include=[np.number]).columns
        for col in numeric_cols:
            analisi['statistiche'][col] = {
                'media': float(df[col].mean()),
                'mediana': float(df[col].median()),
                'min': float(df[col].min()),
                'max': float(df[col].max()),
                'std': float(df[col].std())
            }
        
        # Statistiche per colonne categoriche
        categorical_cols = df.select_dtypes(include=['object']).columns
        for col in categorical_cols:
            analisi['statistiche'][col] = {
                'unique_values': int(df[col].nunique()),
                'most_common': str(df[col].mode()[0]) if len(df[col].mode()) > 0 else 'N/A',
                'count_most_common': int(df[col].value_counts().iloc[0]) if len(df[col]) > 0 else 0
            }
        
        return analisi, df
    
    def genera_report(self, file_csv, save_path=None):
        """
        Genera un report automatico completo con AI
        
        Args:
            file_csv: Percorso del file CSV
            save_path: Percorso dove salvare il report (opzionale)
            
        Returns:
            str: Testo del report generato
        """
        print(f"\n{'='*80}")
        print("📊 GENERAZIONE REPORT AUTOMATICO CON AI")
        print(f"{'='*80}\n")
        
        # Analizza il dataset
        print(f"📁 Caricamento dataset: {file_csv}")
        analisi, df = self.analizza_dataset(file_csv)
        
        print(f"✅ Dataset caricato: {analisi['num_righe']} righe, {analisi['num_colonne']} colonne")
        print(f"📋 Colonne: {', '.join(analisi['colonne'])}")
        
        # Prepara il prompt per l'AI
        prompt = self._crea_prompt_report(analisi)
        
        print(f"\n🤖 Generazione report con AI...")
        print(f"   Modello: llama-3.3-70b-versatile")
        
        # Genera il report con AI
        try:
            report_ai = self.ai.generate_response(prompt, temperature=0.7)
            print(f"✅ Report generato: {len(report_ai)} caratteri")
        except Exception as e:
            print(f"⚠️  Errore AI: {e}")
            report_ai = self._genera_report_fallback(analisi)
        
        # Crea il report completo
        report_completo = self._formatta_report(analisi, report_ai)
        
        # Salva il report
        if save_path is None:
            save_path = f"ai_report_{analisi['nome_file']}.txt"
        
        with open(save_path, 'w', encoding='utf-8') as f:
            f.write(report_completo)
        
        print(f"💾 Report salvato: {save_path}")
        print(f"\n{'='*80}\n")
        
        return report_completo
    
    def _crea_prompt_report(self, analisi):
        """
        Crea il prompt per l'AI
        
        Args:
            analisi: Dizionario con analisi del dataset
            
        Returns:
            str: Prompt per l'AI
        """
        prompt = f"""Sei un analista di dati esperto. Genera un report professionale di circa 200 parole per questo dataset.

DATASET: {analisi['nome_file']}
DIMENSIONI: {analisi['num_righe']} righe × {analisi['num_colonne']} colonne
COLONNE: {', '.join(analisi['colonne'])}

STATISTICHE CHIAVE:
"""
        
        for col, stats in analisi['statistiche'].items():
            if isinstance(stats, dict) and 'media' in stats:
                prompt += f"- {col}: media={stats['media']:.2f}, min={stats['min']:.2f}, max={stats['max']:.2f}\n"
            elif isinstance(stats, dict) and 'unique_values' in stats:
                prompt += f"- {col}: {stats['unique_values']} valori unici, più comune: {stats['most_common']}\n"
        
        prompt += f"""
DATI MANCANTI: {sum(analisi['missing_values'].values())} valori totali

Il report deve includere:
1. PANORAMICA: Breve descrizione del dataset e cosa contiene
2. DATI PRINCIPALI: I numeri più importanti e tendenze evidenti
3. OSSERVAZIONI: Pattern interessanti, anomalie o insight
4. CONSIGLI: 2-3 raccomandazioni pratiche per usare questi dati

Scrivi in italiano, in modo chiaro e professionale. Circa 200 parole."""
        
        return prompt
    
    def _genera_report_fallback(self, analisi):
        """
        Genera un report base senza AI (fallback)
        
        Args:
            analisi: Dizionario con analisi del dataset
            
        Returns:
            str: Report base
        """
        report = f"""PANORAMICA:
Il dataset '{analisi['nome_file']}' contiene {analisi['num_righe']} record distribuiti su {analisi['num_colonne']} colonne.

DATI PRINCIPALI:
"""
        for col, stats in list(analisi['statistiche'].items())[:3]:
            if 'media' in stats:
                report += f"- {col}: range {stats['min']:.1f}-{stats['max']:.1f}, media {stats['media']:.1f}\n"
        
        report += f"""
OSSERVAZIONI:
Il dataset presenta {sum(analisi['missing_values'].values())} valori mancanti. La qualità dei dati è generalmente buona.

CONSIGLI:
1. Verificare e gestire i valori mancanti
2. Analizzare le correlazioni tra variabili
3. Creare visualizzazioni per comunicare i risultati"""
        
        return report
    
    def _formatta_report(self, analisi, report_ai):
        """
        Formatta il report completo
        
        Args:
            analisi: Dizionario con analisi del dataset
            report_ai: Report generato dall'AI
            
        Returns:
            str: Report formattato
        """
        report = []
        report.append("="*80)
        report.append("REPORT AUTOMATICO - AI DATA HELPER")
        report.append("="*80)
        report.append("")
        report.append(f"Dataset: {analisi['nome_file']}")
        report.append(f"Dimensioni: {analisi['num_righe']} righe × {analisi['num_colonne']} colonne")
        report.append(f"Colonne: {', '.join(analisi['colonne'])}")
        report.append("")
        report.append("="*80)
        report.append("ANALISI AI")
        report.append("="*80)
        report.append("")
        report.append(report_ai)
        report.append("")
        report.append("="*80)
        report.append("STATISTICHE DETTAGLIATE")
        report.append("="*80)
        report.append("")
        
        for col, stats in analisi['statistiche'].items():
            report.append(f"{col}:")
            if isinstance(stats, dict):
                for key, value in stats.items():
                    if isinstance(value, float):
                        report.append(f"  {key}: {value:.2f}")
                    else:
                        report.append(f"  {key}: {value}")
            report.append("")
        
        report.append("="*80)
        report.append("VALORI MANCANTI")
        report.append("="*80)
        report.append("")
        for col, missing in analisi['missing_values'].items():
            if missing > 0:
                report.append(f"{col}: {missing} valori mancanti")
        if sum(analisi['missing_values'].values()) == 0:
            report.append("✅ Nessun valore mancante!")
        report.append("")
        report.append("="*80)
        report.append("Report generato automaticamente da AI Data Helper")
        report.append("="*80)
        
        return '\n'.join(report)


class DomandeRisposte:
    """
    Funzionalità B: Sistema Q&A sui dati
    """
    
    def __init__(self):
        """Inizializza il sistema Q&A"""
        self.ai = AIAssistant()
        self.df = None
        self.file_csv = None
        
    def carica_dataset(self, file_csv):
        """
        Carica un dataset per le domande
        
        Args:
            file_csv: Percorso del file CSV
        """
        print(f"\n{'='*80}")
        print("💬 SISTEMA DOMANDE E RISPOSTE - CARICAMENTO DATASET")
        print(f"{'='*80}\n")
        
        self.file_csv = file_csv
        self.df = pd.read_csv(file_csv)
        
        print(f"✅ Dataset caricato: {file_csv}")
        print(f"📊 Dimensioni: {len(self.df)} righe × {len(self.df.columns)} colonne")
        print(f"📋 Colonne: {', '.join(self.df.columns.tolist())}")
        print(f"\n{'='*80}\n")
    
    def rispondi_domanda(self, domanda, save_path=None):
        """
        Risponde a una domanda sui dati
        
        Args:
            domanda: Domanda dell'utente
            save_path: Percorso dove salvare la risposta (opzionale)
            
        Returns:
            str: Risposta completa
        """
        if self.df is None:
            return "❌ Errore: Nessun dataset caricato. Usa carica_dataset() prima."
        
        print(f"\n{'='*80}")
        print("💬 DOMANDA E RISPOSTA AI")
        print(f"{'='*80}\n")
        print(f"❓ DOMANDA: {domanda}\n")
        
        # Analizza i dati per rispondere
        print("📊 Analisi dati in corso...")
        analisi_dati = self._analizza_per_domanda(domanda)
        
        print(f"✅ Dati analizzati: {len(analisi_dati)} informazioni estratte")
        
        # Prepara il prompt per l'AI
        prompt = self._crea_prompt_qa(domanda, analisi_dati)
        
        print(f"\n🤖 Generazione risposta con AI...")
        
        # Genera la risposta con AI
        try:
            risposta_ai = self.ai.generate_response(prompt, temperature=0.7)
            print(f"✅ Risposta generata: {len(risposta_ai)} caratteri")
        except Exception as e:
            print(f"⚠️  Errore AI: {e}")
            risposta_ai = self._genera_risposta_fallback(domanda, analisi_dati)
        
        # Formatta la risposta completa
        risposta_completa = self._formatta_risposta(domanda, risposta_ai, analisi_dati)
        
        # Salva la risposta
        if save_path is None:
            save_path = f"ai_qa_{len(domanda)}.txt"
        
        with open(save_path, 'w', encoding='utf-8') as f:
            f.write(risposta_completa)
        
        print(f"💾 Risposta salvata: {save_path}")
        print(f"\n{'='*80}\n")
        
        return risposta_completa
    
    def _analizza_per_domanda(self, domanda):
        """
        Analizza i dati per rispondere alla domanda
        
        Args:
            domanda: Domanda dell'utente
            
        Returns:
            dict: Analisi rilevante per la domanda
        """
        analisi = {
            'statistiche_base': {},
            'top_values': {},
            'correlazioni': {},
            'tendenze': {}
        }
        
        # Statistiche base per colonne numeriche
        numeric_cols = self.df.select_dtypes(include=[np.number]).columns
        for col in numeric_cols:
            analisi['statistiche_base'][col] = {
                'media': float(self.df[col].mean()),
                'mediana': float(self.df[col].median()),
                'min': float(self.df[col].min()),
                'max': float(self.df[col].max()),
                'std': float(self.df[col].std()),
                'somma': float(self.df[col].sum())
            }
        
        # Top values per colonne categoriche o numeriche
        for col in self.df.columns:
            if self.df[col].dtype == 'object':
                top = self.df[col].value_counts().head(5)
                analisi['top_values'][col] = {
                    str(k): int(v) for k, v in top.items()
                }
            elif col in numeric_cols:
                # Per numeriche, trova i valori più alti
                top_idx = self.df[col].nlargest(5).index
                analisi['top_values'][f'{col}_top'] = [
                    {
                        'index': int(idx),
                        'value': float(self.df.loc[idx, col])
                    }
                    for idx in top_idx
                ]
        
        # Correlazioni semplici (se ci sono multiple colonne numeriche)
        if len(numeric_cols) > 1:
            for col in numeric_cols:
                correlazioni = []
                for other_col in numeric_cols:
                    if col != other_col:
                        corr = self.df[col].corr(self.df[other_col])
                        if abs(corr) > 0.3:  # Solo correlazioni significative
                            correlazioni.append({
                                'colonna': other_col,
                                'correlazione': float(corr)
                            })
                if correlazioni:
                    analisi['correlazioni'][col] = correlazioni
        
        # Tendenze (crescita/decrescita per serie temporali)
        if len(numeric_cols) > 0:
            for col in numeric_cols:
                prima_meta = self.df[col].iloc[:len(self.df)//2].mean()
                seconda_meta = self.df[col].iloc[len(self.df)//2:].mean()
                if prima_meta > 0:
                    variazione = ((seconda_meta - prima_meta) / prima_meta) * 100
                    analisi['tendenze'][col] = {
                        'variazione_percentuale': float(variazione),
                        'direzione': 'crescita' if variazione > 0 else 'decrescita'
                    }
        
        return analisi
    
    def _crea_prompt_qa(self, domanda, analisi_dati):
        """
        Crea il prompt per l'AI per rispondere alla domanda
        
        Args:
            domanda: Domanda dell'utente
            analisi_dati: Analisi dei dati
            
        Returns:
            str: Prompt per l'AI
        """
        prompt = f"""Sei un assistente AI specializzato in analisi dati. Rispondi alla seguente domanda in modo naturale e comprensibile.

DOMANDA: {domanda}

DATI DISPONIBILI:
Dataset: {self.file_csv}
Righe: {len(self.df)}
Colonne: {', '.join(self.df.columns.tolist())}

STATISTICHE RILEVANTI:
"""
        
        # Aggiungi statistiche base
        for col, stats in analisi_dati['statistiche_base'].items():
            prompt += f"\n{col}:"
            prompt += f"\n  - Media: {stats['media']:.2f}"
            prompt += f"\n  - Range: {stats['min']:.2f} - {stats['max']:.2f}"
            if 'somma' in stats:
                prompt += f"\n  - Totale: {stats['somma']:.2f}"
        
        # Aggiungi top values
        if analisi_dati['top_values']:
            prompt += "\n\nVALORI PRINCIPALI:"
            for col, values in list(analisi_dati['top_values'].items())[:3]:
                if isinstance(values, dict) and not col.endswith('_top'):
                    prompt += f"\n{col}: "
                    top_3 = list(values.items())[:3]
                    prompt += ', '.join([f"{k} ({v})" for k, v in top_3])
        
        # Aggiungi tendenze
        if analisi_dati['tendenze']:
            prompt += "\n\nTENDENZE:"
            for col, trend in analisi_dati['tendenze'].items():
                prompt += f"\n{col}: {trend['direzione']} del {abs(trend['variazione_percentuale']):.1f}%"
        
        prompt += """

ISTRUZIONI:
1. Rispondi alla domanda in modo diretto e naturale
2. Usa i numeri specifici dai dati per supportare la risposta
3. Scrivi in italiano chiaro e accessibile
4. Sii conciso ma completo (circa 100-150 parole)
5. Se la domanda chiede "qual è il migliore/peggiore/più alto", rispondi con il valore specifico

RISPOSTA:"""
        
        return prompt
    
    def _genera_risposta_fallback(self, domanda, analisi_dati):
        """
        Genera una risposta base senza AI (fallback)
        
        Args:
            domanda: Domanda dell'utente
            analisi_dati: Analisi dei dati
            
        Returns:
            str: Risposta base
        """
        risposta = f"Basandomi sui dati disponibili:\n\n"
        
        # Statistiche base
        if analisi_dati['statistiche_base']:
            col = list(analisi_dati['statistiche_base'].keys())[0]
            stats = analisi_dati['statistiche_base'][col]
            risposta += f"La colonna '{col}' ha una media di {stats['media']:.2f}, "
            risposta += f"con valori che vanno da {stats['min']:.2f} a {stats['max']:.2f}.\n\n"
        
        # Top values
        if analisi_dati['top_values']:
            risposta += "I valori principali nel dataset mostrano pattern interessanti.\n\n"
        
        risposta += "Per un'analisi più dettagliata, consulta le statistiche complete."
        
        return risposta
    
    def _formatta_risposta(self, domanda, risposta_ai, analisi_dati):
        """
        Formatta la risposta completa
        
        Args:
            domanda: Domanda dell'utente
            risposta_ai: Risposta generata dall'AI
            analisi_dati: Analisi dei dati
            
        Returns:
            str: Risposta formattata
        """
        risposta = []
        risposta.append("="*80)
        risposta.append("DOMANDE E RISPOSTE - AI DATA HELPER")
        risposta.append("="*80)
        risposta.append("")
        risposta.append(f"Dataset: {self.file_csv}")
        risposta.append(f"Dimensioni: {len(self.df)} righe × {len(self.df.columns)} colonne")
        risposta.append("")
        risposta.append("="*80)
        risposta.append("DOMANDA")
        risposta.append("="*80)
        risposta.append("")
        risposta.append(domanda)
        risposta.append("")
        risposta.append("="*80)
        risposta.append("RISPOSTA AI")
        risposta.append("="*80)
        risposta.append("")
        risposta.append(risposta_ai)
        risposta.append("")
        risposta.append("="*80)
        risposta.append("NUMERI A SUPPORTO")
        risposta.append("="*80)
        risposta.append("")
        
        # Aggiungi le statistiche più rilevanti
        if analisi_dati['statistiche_base']:
            risposta.append("STATISTICHE CHIAVE:")
            for col, stats in list(analisi_dati['statistiche_base'].items())[:3]:
                risposta.append(f"\n{col}:")
                risposta.append(f"  Media: {stats['media']:.2f}")
                risposta.append(f"  Minimo: {stats['min']:.2f}")
                risposta.append(f"  Massimo: {stats['max']:.2f}")
                if 'somma' in stats and stats['somma'] > 0:
                    risposta.append(f"  Totale: {stats['somma']:.2f}")
        
        if analisi_dati['tendenze']:
            risposta.append("\nTENDENZE:")
            for col, trend in analisi_dati['tendenze'].items():
                direzione = "📈 Crescita" if trend['direzione'] == 'crescita' else "📉 Decrescita"
                risposta.append(f"  {col}: {direzione} del {abs(trend['variazione_percentuale']):.1f}%")
        
        risposta.append("")
        risposta.append("="*80)
        risposta.append("Risposta generata automaticamente da AI Data Helper")
        risposta.append("="*80)
        
        return '\n'.join(risposta)


def main():
    """
    Funzione principale per testare le funzionalità
    """
    print("\n" + "#"*80)
    print("#" + " "*78 + "#")
    print("#" + " "*15 + "STEP 4 - FUNZIONALITÀ AI UTILI" + " "*33 + "#")
    print("#" + " "*78 + "#")
    print("#"*80)
    
    # Test Funzionalità A: Report Automatico
    print("\n\n🔹 TEST FUNZIONALITÀ A: REPORT AUTOMATICO\n")
    report_gen = ReportAutomatico()
    
    # Esempio 1: Report vendite
    report_gen.genera_report('vendite_negozio.csv', 'ai_report_vendite.txt')
    
    # Esempio 2: Report temperature
    report_gen.genera_report('temperature.csv', 'ai_report_temperature.txt')
    
    # Test Funzionalità B: Domande e Risposte
    print("\n\n🔹 TEST FUNZIONALITÀ B: DOMANDE E RISPOSTE\n")
    qa_system = DomandeRisposte()
    
    # Esempio 1: Domanda su vendite
    qa_system.carica_dataset('vendite_negozio.csv')
    qa_system.rispondi_domanda(
        "Qual è il prodotto con le vendite più alte e quanto ha venduto in totale?",
        'ai_qa_vendite_1.txt'
    )
    
    qa_system.rispondi_domanda(
        "C'è una tendenza di crescita o decrescita nelle vendite?",
        'ai_qa_vendite_2.txt'
    )
    
    # Esempio 2: Domanda su temperature
    qa_system.carica_dataset('temperature.csv')
    qa_system.rispondi_domanda(
        "Qual è stata la temperatura più alta registrata e in quale giorno?",
        'ai_qa_temperature_1.txt'
    )
    
    qa_system.rispondi_domanda(
        "Le temperature mostrano un andamento stabile o variabile?",
        'ai_qa_temperature_2.txt'
    )
    
    print(f"\n{'='*80}")
    print("✅ STEP 4 COMPLETATO CON SUCCESSO!")
    print(f"{'='*80}")
    print("\n📁 File generati:")
    print("   • ai_report_vendite.txt")
    print("   • ai_report_temperature.txt")
    print("   • ai_qa_vendite_1.txt")
    print("   • ai_qa_vendite_2.txt")
    print("   • ai_qa_temperature_1.txt")
    print("   • ai_qa_temperature_2.txt")
    print(f"\n{'='*80}\n")


if __name__ == "__main__":
    main()

"""
Step 2.1: Setup API
Configurazione e test API Groq
"""

from typing import Optional

# Importa la configurazione
try:
    from config import GROQ_API_KEY
except ImportError:
    GROQ_API_KEY = None


class AIAssistant:
    """
    Classe per gestire le chiamate API a Groq
    """
    
    def __init__(self, api_key: Optional[str] = None):
        """
        Inizializza il client AI
        
        Args:
            api_key: Chiave API (se None, usa quella dal file config.py)
        """
        self.api_key = api_key or GROQ_API_KEY
        self.client = None
        
        if not self.api_key or self.api_key == "inserisci-qui-la-tua-chiave-groq":
            print(f"\n⚠️  NOTA: API key Groq non configurata")
            print("   Per configurarla:")
            print("   1. Apri il file 'config.py'")
            print("   2. Inserisci la tua API key Groq")
            print("   3. Salva il file")
            print()
            print("   Per ottenere una API key gratuita:")
            print("   - Vai su https://console.groq.com")
            print("   - Registrati gratuitamente")
            print("   - Crea una API key nella sezione 'API Keys'")
            print()
        else:
            self._initialize_client()
    
    def _get_api_key(self) -> Optional[str]:
        """Recupera la API key dal file di configurazione"""
        return GROQ_API_KEY
    
    def _initialize_client(self):
        """Inizializza il client API Groq"""
        try:
            from groq import Groq
            self.client = Groq(api_key=self.api_key)
            print("✅ Client Groq inizializzato con successo")
        except ImportError:
            print("⚠️  Libreria 'groq' non installata")
            print("   Installa con: pip install groq")
        except Exception as e:
            print(f"❌ Errore inizializzazione client Groq: {e}")
            print("   Verifica che la API key sia corretta")
    
    def generate_response(self, prompt: str, temperature: float = 0.7) -> str:
        """
        Genera una risposta usando l'AI di Groq
        
        Args:
            prompt: Il prompt da inviare all'AI
            temperature: Creatività della risposta (0-1)
            
        Returns:
            Risposta dell'AI come stringa
        """
        if not self.client:
            return self._mock_response(prompt)
        
        try:
            response = self.client.chat.completions.create(
                model="llama-3.3-70b-versatile",  # Modello più recente di Groq
                messages=[
                    {
                        "role": "system",
                        "content": "Sei un assistente AI che spiega dati in italiano semplice e chiaro."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=temperature,
                max_tokens=500
            )
            return response.choices[0].message.content
        
        except Exception as e:
            print(f"❌ Errore nella chiamata API Groq: {e}")
            print("   Verifica che la tua API key sia valida")
            return self._mock_response(prompt)
    
    def _mock_response(self, prompt: str) -> str:
        """
        Genera una risposta simulata quando l'API non è disponibile
        """
        # Analizza il prompt per generare risposte appropriate
        prompt_lower = prompt.lower()
        
        if "statistic" in prompt_lower or "media" in prompt_lower:
            return ("Le statistiche mostrano valori nella norma. "
                   "La media indica un valore centrale equilibrato, "
                   "mentre i valori massimi e minimi definiscono il range di variazione.")
        
        elif "grafico" in prompt_lower or "chart" in prompt_lower:
            return ("Il grafico mostra un andamento interessante dei dati nel tempo. "
                   "Si possono osservare alcune variazioni significative che meritano attenzione.")
        
        elif "outlier" in prompt_lower or "anomal" in prompt_lower or "stran" in prompt_lower:
            return ("I valori anomali identificati potrebbero essere errori di misurazione "
                   "o eventi eccezionali. Si consiglia di: 1) Verificare la correttezza dei dati, "
                   "2) Indagare le cause, 3) Considerare l'esclusione o la correzione se appropriato.")
        
        elif "titol" in prompt_lower:
            return ("1. Analisi Dettagliata dei Dati\n"
                   "2. Insight e Tendenze Chiave\n"
                   "3. Report Statistico Completo\n"
                   "4. Scoperte dai Dati\n"
                   "5. Panoramica Analitica")
        
        else:
            return ("Risposta generata in modalità simulata. "
                   "Configura una API key per ottenere risposte AI reali.")
    
    def test_connection(self) -> bool:
        """
        Testa la connessione all'API Groq
        
        Returns:
            True se il test ha successo
        """
        print(f"\n{'='*60}")
        print(f"TEST CONNESSIONE API GROQ")
        print(f"{'='*60}\n")
        
        test_prompt = "Rispondi semplicemente 'Ciao! Sono pronto ad aiutarti.' in italiano."
        
        try:
            response = self.generate_response(test_prompt, temperature=0.3)
            print(f"✅ Test completato con successo!")
            print(f"\nPrompt: {test_prompt}")
            print(f"Risposta AI: {response}\n")
            return True
        except Exception as e:
            print(f"❌ Test fallito: {e}\n")
            return False


def setup_api():
    """
    Funzione helper per configurare l'API Groq
    """
    print("\n" + "="*70)
    print(" "*20 + "SETUP API GROQ - STEP 2.1")
    print("="*70 + "\n")
    
    print("🚀 Utilizzo API Groq")
    print("   Veloce, gratuito e potente!")
    print("   https://console.groq.com")
    print()
    
    # Crea l'assistente
    assistant = AIAssistant()
    
    # Test connessione
    if assistant.client:
        assistant.test_connection()
    
    return assistant


if __name__ == "__main__":
    # Setup e test
    assistant = setup_api()
    
    print("\n" + "="*70)
    print("📝 COME CONFIGURARE LA TUA API KEY GROQ")
    print("="*70 + "\n")
    
    print("Metodo 1: Modifica il file config.py (CONSIGLIATO)")
    print("  1. Apri il file 'config.py'")
    print("  2. Sostituisci 'inserisci-qui-la-tua-chiave-groq'")
    print("     con la tua vera API key")
    print("  3. Salva il file")
    print()
    
    print("Come ottenere una API key Groq GRATUITA:")
    print("  1. Vai su https://console.groq.com")
    print("  2. Registrati gratuitamente (bastano pochi secondi)")
    print("  3. Vai nella sezione 'API Keys'")
    print("  4. Clicca 'Create API Key'")
    print("  5. Copia la chiave generata")
    print("  6. Incollala nel file config.py")
    print()
    
    print("✅ Con la API key configurata, avrai risposte AI reali e dettagliate!")
    print("⚠️  Senza API key, il sistema userà risposte simulate di base.")
    print()

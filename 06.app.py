import ollama

# Il testo libero da analizzare
testo_descrittivo = """
Mi chiamo Elena Bianchi, ho festeggiato il mio 29esimo compleanno la settimana scorsa. 
Attualmente vivo a Torino e lavoro come interior designer per uno studio di architettura.
"""

# Avvio della chat in modalità streaming
stream = ollama.chat(
    model="llama3.2",
    messages=[
        {
            "role": "system",
            "content": (
                "Sei un assistente specializzato nell'estrazione di dati. Il tuo compito è "
                "analizzare il testo fornito dall'utente ed estrarre esclusivamente tre dettagli chiave: "
                "Nome, Età e Professione. Rispondi RIGIDAMENTE usando questo schema, senza aggiungere "
                "altre parole, saluti o commenti:\n\n"
                "Nome: [Nome trovato]\n"
                "Età: [Età trovata]\n"
                "Professione: [Professione trovata]"
            ),
        },
        {
            "role": "user",
            "content": f"Estrai i dettagli chiave da questo testo:{testo_descrittivo}",
        },
    ],
    stream=True,
)

# Stampa dell'output in tempo reale
for chunk in stream:
    print(chunk["message"]["content"], end="", flush=True)
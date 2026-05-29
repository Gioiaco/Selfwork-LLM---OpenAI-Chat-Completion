import ollama




# Avvio della chat in modalità streaming
stream = ollama.chat(
    model="llama3.2",
    messages=[
        {
            "role": "system", "content": 
         "Sei un insegnante esperto. "
         "Il tuo compito è generare domande di comprensione chiare e pedagogicamente valide basate esclusivamente sul testo fornito, complete di soluzioni."
        },
        {
            "role": "user", "content": 
         "Genera 3 domande di comprensione (1 letterale, 1 inferenziale, 1 critica) sulla prima guerra mondiale. Includi le soluzioni in fondo"
        },
    ],
    stream=True,
)


for chunk in stream:
    print(chunk["message"]["content"], end="", flush=True)
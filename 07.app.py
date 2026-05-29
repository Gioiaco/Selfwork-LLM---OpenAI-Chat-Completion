import ollama

# Il testo libero da analizzare


# Avvio della chat in modalità streaming
stream = ollama.chat(
    model="llama3.2",
    messages=[
        {
            "role": "system",
            "content": (
                 "Sei un giornalista amatoriale che riassume un articolo di notizie."
         "Riassumi il seguente testo in unsinglolo paragrafo di un massimo 255 caratteri."
            ),
        },
        {
            "role": "user",
            "content": "Buongiorno mi puoi descrivere la seconda guerra mondiale?",
        },
    ],
    stream=True,
)


for chunk in stream:
    print(chunk["message"]["content"], end="", flush=True)
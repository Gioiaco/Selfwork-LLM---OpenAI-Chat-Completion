# https://ollama.com/
# il piu' facile da utilizzare, con LLaMA3, llava (x le immagini)
# ottimizza l'esecuzione dei modelli LLM Open sulle varie architetture
# $ ollama run llama3.2
# https://github.com/ollama/ollama/blob/main/docs/api.md
#
# $ pip install ollama
# $ pip install chainlit
#
# $ chainlit run 04.app.py
#
# oppure
#
# $ python3 -m chainlit run 04.app.py


import chainlit as cl
import ollama


# Funzione chiamata all'inizio della chat per inizializzare la sessione utente
@cl.on_chat_start
def on_chat_start():
    """
    Inizializza la sessione utente con un messaggio del sistema.
    Questo messaggio definisce il ruolo del chatbot.
    """
    cl.user_session.set(
        "messages",
        [
            {
                "role": "system",  # o developer
                "content": """
                      Sei un assistente AI esperto e cordiale, pronto ad aiutare l'utente con qualsiasi domanda. Fornisci risposte accurate e dettagliate, mantenendo un tono amichevole ma professionale. Concludi tutti i messaggi con una barzelletta simpatica e scherzosa. Usa tante emoticon.
                      """,
            }
        ],
    )


# Funzione per gestire i messaggi dell'utente e generare risposte
@cl.on_message
async def handle_message(message: cl.Message):
    """
    Gestisce i messaggi inviati dall'utente, li passa al modello e restituisce le risposte.

    Args:
        message (cl.Message): Messaggio ricevuto dall'utente.
    """
    # Recupera i messaggi salvati nella sessione utente
    messages = cl.user_session.get("messages", [])
    messages.append({"role": "user", "content": message.content})

    # print(messages)

    # Inizializza un messaggio vuoto per mostrare lo streaming
    response_message = cl.Message(content="")
    await response_message.send()

    try:
        # Invio della richiesta al modello tramite Ollama
        stream = ollama.chat(model="llama3.2", messages=messages, stream=True)

        # Streaming della risposta del modello verso l'utente
        for chunk in stream:
            # print(chunk["message"]["content"])
            await response_message.stream_token(chunk["message"]["content"])

        # Salva la risposta del modello nella sessione
        messages.append({"role": "assistant", "content": response_message.content})
        await response_message.update()
    except Exception as e:
        # Gestione degli errori
        error_message = f"An error occurred: {str(e)}"
        cl.Message(content=error_message).send()
        print(error_message)  # Log dell'errore per debugging

    # Aggiorna i messaggi nella sessione utente
    cl.user_session.set("messages", messages)


# Funzione per gestire la fine della chat
@cl.on_chat_end
def on_chat_end():
    """
    Pulizia e messaggio finale alla fine della chat.
    """
    cl.Message(
        content="""
               Grazie per aver utilizzato il nostro assistente. 
               Buona giornata!
               """
    ).send()

from openai import OpenAI

client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")



response = client.chat.completions.create(
    model="llama3.2",
    messages=[
        {
             "role": "system",
             "content": "Tu sei un assistente che traduce i prodotti da italiano a inglese e viceversa."
        },
           
        {
            "role": "user", "content": "Buongiorno, puoi descrivere il prodotto Coca Cola e poi tradurre la descrizione in inglese?"
        },
    ],
)

print(response.choices[0].message.content)
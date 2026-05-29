


from openai import OpenAI

client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")



response = client.chat.completions.create(
    model="llama3.2",
    messages=[
        {
             "role": "system", "content": 
         "Sei un insegnante esperto. "
         "Il tuo compito è generare domande di comprensione chiare e pedagogicamente valide basate esclusivamente sul testo fornito, complete di soluzioni."
        },
           
        {
            "role": "user", "content": 
            "Genera 3 domande di comprensione (1 letterale, 1 inferenziale, 1 critica) sul seguente argomento la seconda guerra mondiale."
        },
    ],
)

print(response.choices[0].message.content)
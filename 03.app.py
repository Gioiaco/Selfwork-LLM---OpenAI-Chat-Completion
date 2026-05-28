# https://ollama.com/
# il piu' facile da utilizzare, con LLaMA3, llava (x le immagini)
# ottimizza l'esecuzione dei modelli LLM Open sulle varie architetture
# $ ollama run llama3.2
# https://github.com/ollama/ollama/blob/main/docs/api.md
#
# $ pip install langchain_community

from langchain_community.llms import Ollama

llm = Ollama(model="llama3.2")

result = llm.invoke("Qual è il tuo superpotere? se tu fossi un supereroe?")

print(result)

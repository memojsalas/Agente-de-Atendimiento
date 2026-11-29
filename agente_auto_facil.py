import ollama

# Teste inicial de comunicação com o modelo local
resposta = ollama.chat(
    model="qwen2.5:1.5b",
    messages=[{"role": "user", "content": "Olá"}]
)
print("IA respondeu:", resposta["message"]["content"])
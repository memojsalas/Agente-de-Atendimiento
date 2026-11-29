import ollama

def testar_conexao_ia():
    """Envia uma saudação simples para validar se o Ollama está ativo."""
    try:
        # Envia a mensagem "Olá" para o modelo local qwen2.5:1.5b
        resposta = ollama.chat(
            model="qwen2.5:1.5b",
            messages=[{"role": "user", "content": "Olá"}]
        )
        print("Resposta da IA:")
        print(resposta["message"]["content"])
    except Exception as erro:
        print(f"Erro ao conectar com o Ollama. Verifique se o serviço está rodando: {erro}")

if __name__ == "__main__":
    testar_conexao_ia()
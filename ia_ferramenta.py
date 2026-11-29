import re
import ollama

def ver_horarios_livres() -> list[str]:
    """Retorna os horários disponíveis na oficina."""
    return ["08h", "10h", "14h", "16h"]

def extrair_horario_com_ia(mensagem_cliente: str) -> str:
    """Usa o LLM para extrair apenas o horário no formato 'XXh'."""
    prompt_sistema = (
        "Você é um extrator de horários de uma oficina mecânica. "
        "Analise a mensagem do cliente e responda APENAS com o horário solicitado "
        "no formato de dois dígitos seguidos da letra h (ex: 08h, 10h, 14h, 16h). "
        "Não escreva frases, explicações ou pontuação. "
        "Se nenhum horário válido for mencionado, responda apenas: NENHUM."
    )

    resposta = ollama.chat(
        model="qwen2.5:1.5b",
        messages=[
            {"role": "system", "content": prompt_sistema},
            {"role": "user", "content": mensagem_cliente}
        ],
        options={"temperature": 0.0}
    )

    texto_bruto = resposta["message"]["content"].strip()
    correspondencia = re.search(r"\b(\d{1,2})h\b", texto_bruto.lower())
    if correspondencia:
        hora = correspondencia.group(1).zfill(2)
        return f"{hora}h"
    return "NENHUM"

if __name__ == "__main__":
    mensagem = input("Cliente: ")
    horario_pedido = extrair_horario_com_ia(mensagem)
    horarios_livres = ver_horarios_livres()

    print(f"Horário identificado pela IA: {horario_pedido}")
    if horario_pedido in horarios_livres:
        print(f"Sucesso! O horário {horario_pedido} está disponível.")
    else:
        print(f"Horário indisponível ou não entendido. Horários livres: {', '.join(horarios_livres)}")
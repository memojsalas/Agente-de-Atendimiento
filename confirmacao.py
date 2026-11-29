import re
import ollama

def ver_horarios_livres() -> list[str]:
    return ["08h", "10h", "14h", "16h"]

def extrair_horario_com_ia(mensagem_cliente: str) -> str:
    prompt_sistema = (
        "Extraia APENAS o horário mencionado pelo cliente no formato XXh (ex: 08h, 14h). "
        "Responda somente com o horário ou NENHUM."
    )
    resposta = ollama.chat(
        model="qwen2.5:1.5b",
        messages=[
            {"role": "system", "content": prompt_sistema},
            {"role": "user", "content": mensagem_cliente}
        ],
        options={"temperature": 0.0}
    )
    match = re.search(r"\b(\d{1,2})h\b", resposta["message"]["content"].lower())
    return f"{match.group(1).zfill(2)}h" if match else "NENHUM"

def salvar_agendamento(horario: str, placa: str, marca: str, modelo: str, telefone: str):
    """Grava os dados confirmados no arquivo agendamentos.txt."""
    with open("agendamentos.txt", "a", encoding="utf-8") as arquivo:
        linha = (
            f"Horário: {horario} | Placa: {placa} | "
            f"Veículo: {marca} {modelo} | Telefone: {telefone}\n"
        )
        arquivo.write(linha)

if __name__ == "__main__":
    mensagem = input("Digite seu pedido de revisão: ")
    horario = extrair_horario_com_ia(mensagem)
    livres = ver_horarios_livres()

    if horario in livres:
        print(f"\nO horário {horario} está disponível! Informe os dados para continuar:")
        placa = input("1. Placa do veículo: ").strip().upper()
        marca = input("2. Marca do veículo: ").strip()
        modelo = input("3. Modelo do veículo: ").strip()
        telefone = input("4. Número telefônico: ").strip()

        confirmacao = input("\nConfirmar agendamento? (S/N): ").strip().upper()
        if confirmacao == "S":
            salvar_agendamento(horario, placa, marca, modelo, telefone)
            print("Agendamento salvo com sucesso em agendamentos.txt!")
        else:
            print("Agendamento cancelado pelo atendente/cliente. Nenhum dado foi salvo.")
    else:
        print(f"Horário indisponível. Horários livres: {', '.join(livres)}")
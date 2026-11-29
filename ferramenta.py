def ver_horarios_livres() -> list[str]:
    """
    Ferramenta simulada que retorna a lista fixa de horários disponíveis
    na Oficina Mecânica Auto Fácil.
    """
    return ["08h", "10h", "14h", "16h"]

if __name__ == "__main__":
    horarios = ver_horarios_livres()
    print("Horários disponíveis hoje:", ", ".join(horarios))
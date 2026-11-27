LIMITE_ATRASO_LEVE = 7
VALOR_DIARIA_LEVE = 1.50
VALOR_DIARIA_GRAVE = 3.00
TAXA_FIXA_GRAVE = 5.00


def calcular_multa_atraso(dias_atraso: int, perfil_leitor: str = "aluno") -> float:
    if dias_atraso <= 0:
        return 0.0

    if dias_atraso <= LIMITE_ATRASO_LEVE:
        multa = dias_atraso * VALOR_DIARIA_LEVE
    else:
        multa = (dias_atraso * VALOR_DIARIA_GRAVE) + TAXA_FIXA_GRAVE

    perfil = perfil_leitor.strip().lower()

    if perfil == "professor":
        multa = multa * 0.50
    elif perfil == "funcionario":
        multa = multa * 0.80

    if multa > 60.0:
        multa = 60.0

    return round(multa, 2)
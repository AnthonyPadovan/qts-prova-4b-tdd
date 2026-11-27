# ==============================================================================
# PROVA PRATICA DE QTS (4 BIMESTRE): DESENVOLVIMENTO GUIADO POR TESTES (TDD)
#
# Ciclo 1: Escreva primeiro os testes para as regras base de dias de atraso
#          (Fase Red), implemente a funcao em app/biblioteca/emprestimo.py
#          (Fase Green) e refatore com constantes (Fase Refactor).
#
# Ciclo 2: Adicione os novos testes para os descontos por perfil_leitor e
#          teto maximo de 60.0 reais (Fase Novo Red), implemente a regra
#          (Fase Novo Green) e refatore com dicionario (Fase Novo Refactor).
# ==============================================================================

from app.biblioteca.emprestimo import calcular_multa_atraso


def test_sem_atraso():
    assert calcular_multa_atraso(0) == 0.0
    assert calcular_multa_atraso(-3) == 0.0


def test_atraso_leve():
    assert calcular_multa_atraso(1) == 1.5
    assert calcular_multa_atraso(4) == 6.0
    assert calcular_multa_atraso(7) == 10.5


def test_atraso_prolongado():
    assert calcular_multa_atraso(8) == 29.0
    assert calcular_multa_atraso(10) == 35.0

from app.biblioteca.emprestimo import calcular_multa_atraso


def test_sem_atraso():
    assert calcular_multa_atraso(0) == 0.0
    assert calcular_multa_atraso(-3) == 0.0


def test_atraso_leve():
    assert calcular_multa_atraso(1) == 1.5
    assert calcular_multa_atraso(4) == 6.0
    assert calcular_multa_atraso(7) == 10.5


def test_atraso_prolongado():
    assert calcular_multa_atraso(8) == 29.0
    assert calcular_multa_atraso(10) == 35.0


def test_desconto_professor():
    assert calcular_multa_atraso(4, "professor") == 3.0
    assert calcular_multa_atraso(10, " Professor ") == 17.5
    assert calcular_multa_atraso(10, "PROFESSOR") == 17.5


def test_desconto_funcionario():
    assert calcular_multa_atraso(10, "funcionario") == 28.0


def test_teto_maximo():
    assert calcular_multa_atraso(25, "aluno") == 60.0
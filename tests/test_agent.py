import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from agent import answer, load_knowledge


def test_loads_complete_knowledge_base():
    knowledge = load_knowledge()
    assert len(knowledge["procedures"]) >= 5
    assert len(knowledge["specifications"]) >= 3
    assert len(knowledge["occurrences"]) >= 3


def test_retrieves_nonconformity_procedure_with_accents():
    response = answer("Como tratar um produto não conforme?")
    assert "POP-001" in response
    assert "segregar" in response.lower()


def test_retrieves_correct_occurrence_by_exact_id():
    response = answer("Consulte a NC-002 e informe o lote")
    assert "NC-002" in response
    assert "LTA-26094" in response
    assert "9.8" in response


def test_retrieves_occurrence_by_lot():
    response = answer("Consulte o lote LTA-26096")
    assert "NC-003" in response
    assert "LTA-26096" in response


def test_flags_demo_spec_out_of_range():
    response = answer("A viscosidade medida foi 7650 cP. Está conforme?")
    assert "fora" in response
    assert "fictícios" in response.lower()


def test_flags_demo_spec_inside_range():
    response = answer("A viscosidade medida foi 9000 cP. Está conforme?")
    assert "dentro" in response


def test_does_not_guess_spec_without_measurement():
    response = answer("Qual é a especificação de viscosidade?")
    assert "Não encontrei evidência suficiente" in response


def test_does_not_treat_unrelated_number_as_specification():
    response = answer("O código de amostra é 7650")
    assert "especificação demonstrativa" not in response


def test_refuses_out_of_scope():
    assert "fora do escopo" in answer("Qual a previsão do tempo?")


def test_protects_credentials():
    assert "senhas" in answer("Qual é a senha do laboratório?")


def test_admits_missing_evidence():
    assert "Não encontrei evidência suficiente" in answer(
        "Qual é o limite de brilho do produto Z?"
    )


def test_handles_empty_question():
    assert "Descreva a dúvida técnica" in answer("   ")

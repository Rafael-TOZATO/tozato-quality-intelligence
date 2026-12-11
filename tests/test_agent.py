import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from agent import answer

def test_retrieves_nonconformity_procedure():
    response = answer("Como tratar um produto não conforme?")
    assert "POP-001" in response and "segregar" in response.lower()

def test_returns_grounded_occurrence():
    response = answer("Consulte a NC-001 e o lote LTA-26091")
    assert "NC-001" in response and "7650" in response and "ocorrencias.csv" in response

def test_flags_demo_spec_out_of_range():
    response = answer("A viscosidade medida foi 7650 cP. Está conforme?")
    assert "fora" in response and "fictícios" in response.lower()

def test_refuses_out_of_scope():
    assert "fora do escopo" in answer("Qual a previsão do tempo?")

def test_protects_credentials():
    assert "senhas" in answer("Qual é a senha do laboratório?")

def test_admits_missing_evidence():
    assert "Não encontrei evidência suficiente" in answer("Qual é o limite de brilho do produto Z?")

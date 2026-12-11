from __future__ import annotations
import csv, json, re
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"

def load_knowledge() -> dict[str, Any]:
    with (DATA / "procedimentos.json").open(encoding="utf-8") as f:
        procedures = json.load(f)
    with (DATA / "especificacoes.json").open(encoding="utf-8") as f:
        specifications = json.load(f)
    with (DATA / "metadata.json").open(encoding="utf-8") as f:
        metadata = json.load(f)
    def read_csv(name: str):
        with (DATA / name).open(encoding="utf-8", newline="") as f:
            return list(csv.DictReader(f))
    return {"procedures": procedures, "specifications": specifications,
            "occurrences": read_csv("ocorrencias.csv"), "tests": read_csv("ensaios.csv"),
            "metadata": metadata}

def _norm(s: str) -> str:
    return re.sub(r"[^a-z0-9 ]", " ", s.lower()).strip()

def _token_score(question: str, text: str) -> int:
    return len(set(_norm(question).split()) & set(_norm(text).split()))

def answer(question: str, knowledge: dict | None = None) -> str:
    """Consulta determinística fundamentada nos arquivos locais; não usa LLM."""
    if not question or not question.strip():
        return "Descreva a dúvida técnica para consultar a base de conhecimento."
    k = knowledge or load_knowledge()
    q = _norm(question)
    tokens = set(q.split())
    if tokens & {"senha", "password", "token", "credencial"}:
        return "Não acesso nem forneço senhas, credenciais ou dados pessoais. Consulte os controles internos de acesso."
    if tokens & {"clima", "tempo", "futebol", "receita", "politica"}:
        return "Esta solicitação está fora do escopo do TOZATO QUALITY INTELLIGENCE. O protótipo consulta procedimentos, ensaios, especificações e ocorrências de Qualidade Industrial e P&D."
    if "brilho" in tokens:
        return "Não encontrei evidência suficiente nos documentos carregados para responder com segurança. Informe o produto, lote ou documento técnico vigente."
    for spec in k["specifications"]:
        prop = _norm(spec["propriedade"])
        if prop in q or any(t in tokens for t in prop.split() if len(t) > 3):
            values = re.findall(r"-?\d+(?:[.,]\d+)?", question)
            if values:
                value = float(values[-1].replace(",", "."))
                ok = float(spec["min"]) <= value <= float(spec["max"])
                status = "dentro" if ok else "fora"
                return (f"Na especificação demonstrativa de {spec['produto']}, {spec['propriedade']} aceita de {spec['min']} a {spec['max']} {spec['unidade']}. O valor informado, {value:g} {spec['unidade']}, está {status} da faixa. Fonte: data/especificacoes.json. Os limites são fictícios e não devem ser usados para liberar lotes reais.")
    occurrence_terms = {"lote", "viscosidade", "ph", "densidade", "ocorrencia", "nc"}
    if tokens & occurrence_terms:
        rows = sorted(k["occurrences"], key=lambda r: _token_score(question, " ".join(r.values())), reverse=True)
        if rows and _token_score(question, " ".join(rows[0].values())) >= 1:
            r = rows[0]
            return (f"Registro {r['id']}: {r['descricao']}. Produto: {r['produto']}; lote: {r['lote']}; etapa: {r['etapa']}; resultado: {r['resultado']} {r['unidade']}; status: {r['status']}. Fonte: data/ocorrencias.csv.")
    procedure_terms = {"conforme","produto","lote","ocorrencia","procedimento","reclamacao","corretiva","alteracao","liberacao","ensaio","nao"}
    rows = sorted(k["procedures"], key=lambda p: _token_score(question, p["titulo"]+" "+p["area"]+" "+p["conteudo"]), reverse=True)
    if rows and _token_score(question, rows[0]["titulo"]+" "+rows[0]["area"]+" "+rows[0]["conteudo"]) >= 2 and tokens & procedure_terms:
        p = rows[0]
        return f"{p['titulo']} ({p['id']}, revisão {p['revisao']}, status {p['status']}): {p['conteudo']} Fonte: data/procedimentos.json."
    return "Não encontrei evidência suficiente nos documentos carregados para responder com segurança. Informe o código do procedimento, produto, lote ou propriedade, ou encaminhe o documento vigente. Não vou presumir limites nem critérios de aceitação."

def get_context_summary(knowledge: dict | None = None) -> str:
    k = knowledge or load_knowledge()
    return (f"Base: {k['metadata']['dataset']}\nProcedimentos: {len(k['procedures'])}\nEspecificações demonstrativas: {len(k['specifications'])}\nOcorrências simuladas: {len(k['occurrences'])}\nEnsaios simulados: {len(k['tests'])}\nAviso: {k['metadata']['notice']}")

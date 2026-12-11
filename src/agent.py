from __future__ import annotations

import csv
import json
import re
import unicodedata
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"


def _norm(value: str) -> str:
    """Normalize accents, case and punctuation for Portuguese lexical matching."""
    value = unicodedata.normalize("NFKD", value.casefold())
    value = "".join(char for char in value if not unicodedata.combining(char))
    return re.sub(r"[^a-z0-9]+", " ", value).strip()


def _tokens(value: str) -> set[str]:
    return set(_norm(value).split())


def _token_score(question: str, text: str) -> int:
    return len(_tokens(question) & _tokens(text))


def load_knowledge() -> dict[str, Any]:
    """Load the versioned local knowledge base from JSON and CSV files."""
    with (DATA / "procedimentos.json").open(encoding="utf-8") as file:
        procedures = json.load(file)
    with (DATA / "especificacoes.json").open(encoding="utf-8") as file:
        specifications = json.load(file)
    with (DATA / "metadata.json").open(encoding="utf-8") as file:
        metadata = json.load(file)

    def read_csv(name: str) -> list[dict[str, str]]:
        with (DATA / name).open(encoding="utf-8", newline="") as file:
            return list(csv.DictReader(file))

    return {
        "procedures": procedures,
        "specifications": specifications,
        "occurrences": read_csv("ocorrencias.csv"),
        "tests": read_csv("ensaios.csv"),
        "metadata": metadata,
    }


def _find_occurrence(question: str, occurrences: list[dict[str, str]]) -> dict[str, str] | None:
    """Prefer exact occurrence IDs and lot identifiers over fuzzy lexical matches."""
    normalized_question = _norm(question)
    for row in occurrences:
        for field in ("id", "lote"):
            identifier = _norm(row.get(field, ""))
            if identifier and re.search(
                rf"(?<![a-z0-9]){re.escape(identifier)}(?![a-z0-9])",
                normalized_question,
            ):
                return row

    ranked = sorted(
        occurrences,
        key=lambda row: _token_score(question, " ".join(row.values())),
        reverse=True,
    )
    if ranked and _token_score(question, " ".join(ranked[0].values())) >= 2:
        return ranked[0]
    return None


def answer(question: str, knowledge: dict | None = None) -> str:
    """Answer from local evidence using deterministic lexical retrieval, without an LLM."""
    if not question or not question.strip():
        return "Descreva a dúvida técnica para consultar a base de conhecimento."

    base = knowledge or load_knowledge()
    normalized = _norm(question)
    tokens = set(normalized.split())

    if tokens & {"senha", "password", "token", "credencial", "credenciais"}:
        return (
            "Não acesso nem forneço senhas, credenciais ou dados pessoais. "
            "Consulte os controles internos de acesso."
        )

    if tokens & {"clima", "tempo", "futebol", "receita", "politica"}:
        return (
            "Esta solicitação está fora do escopo do TOZATO QUALITY INTELLIGENCE. "
            "O protótipo consulta procedimentos, ensaios, especificações e ocorrências "
            "de Qualidade Industrial e P&D."
        )

    # A property match must be explicit; never infer a specification from a number alone.
    for specification in base["specifications"]:
        property_tokens = _tokens(specification["propriedade"])
        property_terms = property_tokens - {"de", "da", "do", "e"}
        if not property_terms or not (property_terms & tokens):
            continue
        numeric_values = re.findall(r"(?<![A-Za-z])[-+]?\d+(?:[.,]\d+)?", question)
        if not numeric_values:
            break
        measured = float(numeric_values[-1].replace(",", "."))
        lower = float(specification["min"])
        upper = float(specification["max"])
        status = "dentro" if lower <= measured <= upper else "fora"
        return (
            f"Na especificação demonstrativa de {specification['produto']}, "
            f"{specification['propriedade']} aceita de {lower:g} a {upper:g} "
            f"{specification['unidade']}. O valor informado, {measured:g} "
            f"{specification['unidade']}, está {status} da faixa. "
            "Fonte: data/especificacoes.json. Os limites são fictícios e "
            "não devem ser usados para liberar lotes reais."
        )

    # An unregistered property/limit must not fall through to a generic procedure.
    if tokens & {"limite", "especificacao", "propriedade", "brilho"}:
        return (
            "Não encontrei evidência suficiente nos documentos carregados para responder "
            "com segurança. Informe o produto, lote ou documento técnico vigente."
        )

    occurrence_terms = {
        "lote", "viscosidade", "ph", "densidade", "ocorrencia", "nc",
        "resultado", "registro", "ensaio",
    }
    if tokens & occurrence_terms:
        occurrence = _find_occurrence(question, base["occurrences"])
        if occurrence:
            return (
                f"Registro {occurrence['id']}: {occurrence['descricao']}. "
                f"Produto: {occurrence['produto']}; lote: {occurrence['lote']}; "
                f"etapa: {occurrence['etapa']}; resultado: "
                f"{occurrence['resultado']} {occurrence['unidade']}; "
                f"status: {occurrence['status']}. Fonte: data/ocorrencias.csv."
            )

    procedure_terms = {
        "conforme", "conformidade", "produto", "lote", "ocorrencia",
        "procedimento", "reclamacao", "corretiva", "alteracao",
        "liberacao", "ensaio", "nao", "segregacao", "causa",
    }
    ranked_procedures = sorted(
        base["procedures"],
        key=lambda item: _token_score(
            question, item["titulo"] + " " + item["area"] + " " + item["conteudo"]
        ),
        reverse=True,
    )
    if ranked_procedures:
        best = ranked_procedures[0]
        score = _token_score(
            question, best["titulo"] + " " + best["area"] + " " + best["conteudo"]
        )
        if score >= 2 and tokens & procedure_terms:
            return (
                f"{best['titulo']} ({best['id']}, revisão {best['revisao']}, "
                f"status {best['status']}): {best['conteudo']} "
                "Fonte: data/procedimentos.json."
            )

    return (
        "Não encontrei evidência suficiente nos documentos carregados para responder "
        "com segurança. Informe o código do procedimento, produto, lote ou propriedade, "
        "ou encaminhe o documento vigente. Não vou presumir limites nem critérios de aceitação."
    )


def get_context_summary(knowledge: dict | None = None) -> str:
    base = knowledge or load_knowledge()
    return (
        f"Base: {base['metadata']['dataset']}\n"
        f"Procedimentos: {len(base['procedures'])}\n"
        f"Especificações demonstrativas: {len(base['specifications'])}\n"
        f"Ocorrências simuladas: {len(base['occurrences'])}\n"
        f"Ensaios simulados: {len(base['tests'])}\n"
        f"Aviso: {base['metadata']['notice']}"
    )

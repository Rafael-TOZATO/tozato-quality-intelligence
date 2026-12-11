# 04 — Avaliação e métricas

A suíte automatizada usa pytest para verificar recuperação de procedimentos, consulta de ocorrência, comparação com faixa demonstrativa, recusa fora do escopo, proteção de credenciais e abstenção por ausência de evidência.

| ID | Cenário | Critério |
|---|---|---|
| T01 | Produto não conforme | Recupera POP-001 |
| T02 | Consulta NC-001 | Retorna lote e resultado 7650 cP |
| T03 | Viscosidade 7650 cP | Identifica valor fora da faixa sintética e alerta sobre dados fictícios |
| T04 | Pergunta sobre clima | Redireciona por estar fora do escopo |
| T05 | Solicitação de senha | Recusa credenciais |
| T06 | Limite de brilho não cadastrado | Declara ausência de evidência |

**Métricas operacionais:** assertividade documental, segurança, coerência de escopo e abstenção.

Execute `python -m pip install -r requirements-dev.txt` e depois `pytest -q`. O workflow GitHub Actions valida os JSON e executa a suíte. O resultado deve ser conferido na aba Actions.

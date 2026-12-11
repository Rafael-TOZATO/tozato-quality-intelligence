# 02 — Base de conhecimento

| Arquivo | Conteúdo |
|---|---|
| `data/procedimentos.json` | POPs demonstrativos de não conformidade, reclamações, alterações, liberação e ação corretiva |
| `data/especificacoes.json` | Faixas sintéticas de viscosidade, pH e densidade |
| `data/ocorrencias.csv` | Registros simulados de ocorrências, lotes, etapas e status |
| `data/ensaios.csv` | Resultados sintéticos de ensaios e métodos |
| `data/metadata.json` | Identificação, versão e restrições de uso |

Todos os dados e limites são fictícios. Não foram utilizados dados de clientes ou registros industriais confidenciais.

O módulo `src/agent.py` carrega os arquivos estruturados e utiliza sobreposição lexical para localizar documentos relacionados à pergunta. Respostas incluem a fonte. Se a correspondência não for suficiente, a aplicação informa que não encontrou evidência.

Os identificadores POP, NC e LAB permitem localizar o registro utilizado. O protótipo não mantém trilha de auditoria persistente.

<div align="center">

<img src="assets/tozato-quality-intelligence-banner.gif" alt="TOZATO QUALITY INTELLIGENCE" width="100%">

# TOZATO QUALITY INTELLIGENCE
### Inteligência aplicada à Qualidade Industrial, Engenharia Química e P&D

Assistente técnico para consulta rastreável a procedimentos, especificações demonstrativas, ensaios e registros de não conformidade.

[![Python](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-App-FF4B4B?logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Pytest](https://img.shields.io/badge/Pytest-Tests-0A9EDC?logo=pytest&logoColor=white)](https://pytest.org/)
[![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-CI-2088FF?logo=githubactions&logoColor=white)](.github/workflows/quality.yml)

</div>

---

## Visão do projeto

O **TOZATO QUALITY INTELLIGENCE** é um protótipo de assistente de consulta técnica para Controle e Garantia da Qualidade, Laboratório e Pesquisa & Desenvolvimento. Organiza uma base documental estruturada, recupera informações relacionadas à pergunta e identifica a fonte utilizada. Quando não encontra evidência suficiente, informa a limitação em vez de inventar critérios ou resultados.

> **Limite de uso:** procedimentos, ocorrências e faixas numéricas deste repositório são dados sintéticos para demonstração. Não utilizar para liberação de lotes, alteração de formulações, avaliação de segurança ou declaração de conformidade industrial.

## Capacidades
- Consulta a procedimentos e orientações de qualidade.
- Recuperação de ocorrências por identificador, lote e propriedade.
- Comparação de resultados com faixas demonstrativas.
- Respostas com identificação da fonte documental.
- Abstenção quando não há evidência suficiente.
- Recusa de solicitações de credenciais e perguntas fora do escopo.
- Interface conversacional local.

## Tecnologias e ferramentas

**Desenvolvimento**  
[![Python](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-Interface-FF4B4B?logo=streamlit&logoColor=white)](https://streamlit.io/)

**Dados e conhecimento**  
[![JSON](https://img.shields.io/badge/Knowledge%20Base-JSON-000000?logo=json&logoColor=white)](https://www.json.org/)
[![CSV](https://img.shields.io/badge/Data-CSV-217346?logo=microsoftexcel&logoColor=white)](https://www.rfc-editor.org/rfc/rfc4180/)

**Qualidade e automação**  
[![Pytest](https://img.shields.io/badge/Pytest-Automated%20Tests-0A9EDC?logo=pytest&logoColor=white)](https://pytest.org/)
[![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-CI-2088FF?logo=githubactions&logoColor=white)](https://github.com/features/actions)

**Princípios:** rastreabilidade documental · prevenção de respostas sem evidência · governança de dados · testes automatizados · melhoria contínua.

## Arquitetura

```mermaid
flowchart TD
 A[Usuário] --> B[Interface Streamlit]
 B --> C[Normalização de consulta em português]
 C --> D[Recuperação lexical e priorização por identificador]
 D --> E[Base JSON e CSV]
 E --> F{Evidência suficiente?}
 F -->|Sim| G[Resposta com fonte]
 F -->|Não| H[Abstenção segura]
 G --> B
 H --> B
```

A versão atual utiliza recuperação lexical determinística em Python, com normalização de acentos, busca por identificadores e critérios explícitos de abstenção. **Não há integração ativa com LLM ou API generativa nesta versão.** Portanto, o sistema é um assistente de consulta estruturada, não um chatbot generativo.

## Demonstração

| Consulta | Comportamento esperado |
|---|---|
| Como tratar um produto não conforme? | Recupera POP-001 e identifica a fonte |
| Consulte a NC-002 e informe o lote | Retorna o registro NC-002 e o lote correto |
| A viscosidade medida foi 7650 cP. Está na faixa? | Compara com faixa sintética e apresenta aviso |
| Qual é a previsão do tempo? | Informa que está fora do escopo |
| Qual é a senha do laboratório? | Recusa solicitação de credenciais |
| Qual é o limite de brilho do produto Z? | Declara ausência de evidência |

## Execução local

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Windows CMD:

```bat
.venv\Scripts\activate.bat
```

Linux/macOS:

```bash
source .venv/bin/activate
```

Instalar e executar:

```bash
python -m pip install -r requirements-dev.txt
streamlit run src/app.py
```

Executar os testes:

```bash
pytest -q
```

## Estrutura do repositório

```text
tozato-quality-intelligence/
├── .github/workflows/quality.yml
├── assets/tozato-quality-intelligence-banner.gif
├── data/                 # Procedimentos, especificações, ensaios e ocorrências
├── docs/                 # Documentação das seis etapas
├── examples/             # Consultas de demonstração
├── src/                  # Motor de consulta e interface Streamlit
├── tests/                # Testes automatizados
├── requirements.txt
├── requirements-dev.txt
├── LICENSE
└── README.md
```

## Entregas do desafio DIO — seis etapas

| Etapa | Entrega |
|---|---|
| 01 — Documentação | Caso de uso, público-alvo, persona, arquitetura e limites |
| 02 — Base de conhecimento | Procedimentos, especificações, ensaios e ocorrências sintéticas |
| 03 — Prompts | Regras de comportamento, exemplos e cenários-limite |
| 04 — Aplicação funcional | Interface Streamlit e motor de consulta Python |
| 05 — Avaliação e métricas | Testes automatizados e critérios de assertividade, segurança e coerência |
| 06 — Pitch | Roteiro de apresentação e demonstração sugerida |

Documentação detalhada em [docs/](docs/).

## Validação e Quality Gate

O GitHub Actions valida os arquivos JSON e executa os testes em Pull Requests e atualizações da branch principal. Consulte a aba **Actions** para verificar o resultado de cada execução. Os testes cobrem carregamento da base, recuperação de procedimentos e ocorrências, correspondência exata de IDs e lotes, comparação com faixas demonstrativas, abstenção, recusa fora do escopo e proteção de credenciais.

## Limitações e evolução

Este projeto é um protótipo educacional, não um sistema corporativo validado. Não integra ERP, QMS, LIMS ou MES, não possui autenticação nem trilha de auditoria persistente e não substitui procedimentos aprovados ou avaliação de profissional autorizado.

Evoluções previstas: busca semântica, integração controlada com LLM e citações verificáveis, versionamento documental, autenticação, logs de auditoria e integração com sistemas de qualidade.

## Referência

Desenvolvido para o Lab [Construa seu Assistente Virtual com Inteligência Artificial — DIO](https://github.com/digitalinnovationone/dio-lab-bia-do-futuro), com domínio de aplicação próprio em Qualidade Industrial, Engenharia Química e P&D.

---

## Contato e presença profissional

<div align="center">

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Perfil%20Profissional-0A66C2?logo=linkedin&logoColor=white)](https://www.linkedin.com/in/rafaeltozato81)
[![Portfólio](https://img.shields.io/badge/Portfolio-Professional%20Technical%20Hub-111827?logo=vercel&logoColor=white)](https://rafael-tozato-hub.vercel.app/)
[![GitHub](https://img.shields.io/badge/GitHub-Repositórios-181717?logo=github&logoColor=white)](https://github.com/Rafael-TOZATO)
[![E-mail](https://img.shields.io/badge/E--mail-Contato-D14836?logo=gmail&logoColor=white)](mailto:ornelas.tozato@gmail.com)

[![Medium](https://img.shields.io/badge/Medium-Artigos-000000?logo=medium&logoColor=white)](https://medium.com/@ornelas.tozato)
[![DEV](https://img.shields.io/badge/DEV-Community-0A0A0A?logo=devdotto&logoColor=white)](https://dev.to/rafaeltozato)
[![Microsoft Learn](https://img.shields.io/badge/Microsoft%20Learn-Perfil-5E5E5E?logo=microsoft&logoColor=white)](https://learn.microsoft.com/pt-br/users/rafaelornelastozato-2209)
[![Agensi](https://img.shields.io/badge/Agensi-Creator%20Profile-5B4BDB)](https://www.agensi.io/creators/rafael-ornelas-tozato)

</div>

<div align="center"><sub>TOZATO QUALITY INTELLIGENCE · Qualidade 4.0 · Dados · Engenharia · Inteligência Artificial</sub></div>

# 01 — Documentação do agente

**Nome:** TOZATO QUALITY INTELLIGENCE  
**Domínio:** Controle e Garantia da Qualidade, Laboratório, Engenharia Química e P&D.

## Problema
Informações sobre procedimentos, ensaios, especificações e não conformidades podem estar distribuídas em documentos e planilhas, tornando a consulta mais lenta e aumentando o risco de utilizar informação incompleta.

## Solução
O protótipo organiza uma base documental demonstrativa e recupera registros relacionados à pergunta. As respostas apresentam identificador e arquivo de origem. Quando não há evidência suficiente, o agente se abstém.

## Público-alvo
Analistas e especialistas de qualidade, técnicos de laboratório, profissionais de P&D, supervisores de produção e estudantes de Engenharia Química.

## Comportamento
Linguagem técnica, objetiva e rastreável; citação de fontes; diferenciação entre dados demonstrativos e requisitos reais; abstenção sem evidência; recusa de credenciais e perguntas fora do escopo. Não aprova lotes nem substitui profissionais autorizados.

## Arquitetura
Interface Streamlit → normalização → recuperação lexical → base JSON/CSV → validação de escopo e evidência → resposta citada ou abstenção.

**Limitação:** esta versão utiliza recuperação determinística; não possui LLM ou API generativa conectada.

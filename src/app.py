from pathlib import Path
import sys
import streamlit as st

sys.path.insert(0, str(Path(__file__).resolve().parent))
from agent import answer, get_context_summary, load_knowledge

st.set_page_config(page_title="TOZATO QUALITY INTELLIGENCE", page_icon="🧪", layout="wide")
st.title("TOZATO QUALITY INTELLIGENCE")
st.caption("Assistente técnico de Qualidade Industrial, Engenharia Química, Laboratório e P&D")
st.warning("Protótipo educacional. A base contém registros e limites sintéticos. Não utilize respostas para decisões reais de liberação, segurança ou conformidade.")
knowledge = load_knowledge()
with st.sidebar:
    st.subheader("Base de conhecimento")
    st.code(get_context_summary(knowledge))
    st.markdown("**Escopo**\n- Procedimentos\n- Ensaios e especificações\n- Não conformidades\n- CAPA e investigação de causa")
    if st.button("Limpar conversa"):
        st.session_state.messages = []
        st.rerun()
if "messages" not in st.session_state:
    st.session_state.messages = []
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
prompt = st.chat_input("Ex.: Como tratar um produto não conforme? ou Consulte a NC-001.")
if prompt:
    st.session_state.messages.append({"role":"user","content":prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    response = answer(prompt, knowledge)
    st.session_state.messages.append({"role":"assistant","content":response})
    with st.chat_message("assistant"):
        st.markdown(response)

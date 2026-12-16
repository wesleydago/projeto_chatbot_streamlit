"""
Chatbot com Streamlit e a API da OpenAI.

Executar:  streamlit run main.py
A chave da API fica em .streamlit/secrets.toml (veja o README).
"""
import streamlit as st
from openai import OpenAI

MODELO = "gpt-4o"

st.title("💬 Projeto Chatbot")

# Lê a chave da API dos secrets do Streamlit (nunca deixar a chave no código)
try:
    chave_api = st.secrets["OPENAI_API_KEY"]
except Exception:
    st.error(
        "Chave da OpenAI não encontrada. Crie o arquivo `.streamlit/secrets.toml` "
        'com a linha `OPENAI_API_KEY = "sua-chave"` e reinicie o app.'
    )
    st.stop()

cliente = OpenAI(api_key=chave_api)

# Histórico da conversa: fica guardado enquanto a página estiver aberta
if "lista_mensagens" not in st.session_state:
    st.session_state["lista_mensagens"] = []

for mensagem in st.session_state["lista_mensagens"]:
    st.chat_message(mensagem["role"]).write(mensagem["content"])

texto_usuario = st.chat_input("Digite sua mensagem")

if texto_usuario:
    st.chat_message("user").write(texto_usuario)
    st.session_state["lista_mensagens"].append({"role": "user", "content": texto_usuario})

    try:
        with st.spinner("Pensando..."):
            resposta = cliente.chat.completions.create(
                model=MODELO,
                messages=st.session_state["lista_mensagens"],
            )
        texto_resposta = resposta.choices[0].message.content
    except Exception as erro:
        # Descarta a pergunta que ficou sem resposta, para o histórico não ficar inconsistente
        st.session_state["lista_mensagens"].pop()
        st.error(
            "Não foi possível obter a resposta da IA. Verifique a chave da API, os créditos da "
            f"conta e a conexão com a internet.\n\nDetalhe: {type(erro).__name__}"
        )
    else:
        st.chat_message("assistant").write(texto_resposta)
        st.session_state["lista_mensagens"].append({"role": "assistant", "content": texto_resposta})

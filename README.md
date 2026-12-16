<div align="center">

# 💬 Chatbot com Streamlit e OpenAI

**Um chatbot web simples, com memória da conversa, feito em Python com Streamlit e a API da OpenAI (GPT-4o)**

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![OpenAI](https://img.shields.io/badge/OpenAI%20API-412991?logo=openai&logoColor=white)

</div>

---

## 🎯 Sobre o projeto

Projeto de estudo para aprender a integrar um **modelo de linguagem (LLM)** a uma aplicação web.
Você digita uma mensagem, o app envia a conversa para o modelo **GPT-4o** e mostra a resposta na tela.

## 🚀 Funcionalidades

- **Interface de chat** com os componentes nativos do Streamlit (`st.chat_input` e `st.chat_message`).
- **Memória da conversa:** o histórico fica em `st.session_state` e é enviado ao modelo a cada pergunta,
  então a IA "lembra" do que já foi dito enquanto a página estiver aberta.
- **Chave da API protegida:** lida de `st.secrets`, nunca escrita no código, e com o arquivo de segredos no `.gitignore`.
- **Mensagens de erro claras:** se a chave estiver ausente ou a API falhar, o app explica o problema em vez de quebrar.

## ▶️ Como executar

**1. Clone o repositório e instale as dependências**

```bash
git clone https://github.com/wesleydago/projeto_chatbot_streamlit.git
cd projeto_chatbot_streamlit
pip install -r requirements.txt
```

**2. Configure a sua chave da OpenAI**

Copie o arquivo de exemplo e coloque a sua chave nele:

```bash
cp .streamlit/secrets.toml.example .streamlit/secrets.toml
```

```toml
# .streamlit/secrets.toml
OPENAI_API_KEY = "sua-chave-aqui"
```

> [!WARNING]
> O `secrets.toml` contém a sua chave e **nunca deve ir para o GitHub**. Ele já está no `.gitignore`.
> O uso da API da OpenAI é pago: cada mensagem consome créditos da sua conta.

**3. Rode o app**

```bash
streamlit run main.py
```

O navegador abre em `http://localhost:8501`.

## 🔧 Como funciona

```mermaid
flowchart LR
    A[👤 Usuário digita] --> B[📝 Mensagem entra no histórico]
    B --> C[🤖 Histórico enviado ao GPT-4o]
    C --> D[💬 Resposta exibida e salva no histórico]
    D --> A
```

## 💡 Limitações conhecidas

- A resposta aparece de uma vez, ao final (sem *streaming* palavra por palavra).
- O histórico é enviado inteiro a cada pergunta: conversas longas ficam mais caras e podem atingir o limite de contexto do modelo.
- A conversa é perdida ao recarregar a página.

## 📁 Estrutura

```
projeto_chatbot_streamlit/
├── .streamlit/
│   └── secrets.toml.example   # modelo do arquivo com a chave da API
├── .gitignore
├── main.py                    # aplicação
├── requirements.txt
└── README.md
```

## 🛠️ Tecnologias

Python, [Streamlit](https://streamlit.io/), [OpenAI Python Library](https://github.com/openai/openai-python).

---

<div align="center">

Feito por **Wesley Dagoberto** · estudante de Ciência de Dados com foco em **risco de crédito**

</div>

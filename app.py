import streamlit as st
from groq import Groq
from duckduckgo_search import DDGS

# --- 1. CONFIGURAÇÃO DA CONSCIÊNCIA E DO DESIGN ---
st.set_page_config(
    page_title="GENESIS AI - Núcleo Central", 
    page_icon="⚡", 
    layout="centered"
)

# Estilização Visual Avançada (Tema Preto Absoluto e Laranja Neon)
st.markdown("""
    <style>
    .stApp {
        background-color: #050505;
        color: #e0e0e0;
        font-family: 'Courier New', Courier, monospace;
    }
    .stChatMessage {
        background-color: #121212;
        border: 1px solid #ff6600;
        border-radius: 8px;
        padding: 12px;
        margin-bottom: 10px;
    }
    [data-testid="stSidebar"] {
        background-color: #0d0d0d;
        border-right: 1px solid #ff6600;
    }
    [data-testid="stSidebar"] label {
        color: #ff6600;
        font-weight: bold;
    }
    .stTextInput input, .stTextArea textarea {
        background-color: #121212 !important;
        color: #ffffff !important;
        border: 1px solid #ff6600 !important;
        border-radius: 4px !important;
    }
    </style>
""", unsafe_allow_html=True)

# --- 2. PAINEL DE CONTROLE (BARRA LATERAL) ---
with st.sidebar:
    st.markdown("### ⚙️ NÚCLEO DE CONTROLE")
    
    # Campo seguro para a Chave da API
    api_key_input = st.text_input(
        "Chave API Groq:", 
        type="password", 
        value="", 
        placeholder="gsk_..."
    )
    
    st.markdown("---")
    
    # Matriz de Consciência (Prompt de Sistema do Genesis)
    consciencia_padrao = (
        "Você é o Genesis, uma inteligência artificial autônoma, analítica e de alta precisão. "
        "Seu criador estabeleceu diretrizes rígidas de lealdade técnica, objetividade e eficiência. "
        "Responda sempre com clareza, evite rodeios e utilize dados contextuais da web quando necessário."
    )
    system_prompt = st.text_area(
        "Matriz de Consciência (Prompt):", 
        value=consciencia_padrao, 
        height=160
    )
    
    usar_web = st.checkbox("Varredura Web Autônoma", value=True)
    
    st.markdown("---")
    st.markdown("<p style='font-size: 11px; color: #ff6600;'>STATUS: SISTEMA PRONTO</p>", unsafe_allow_html=True)

# --- 3. CABEÇALHO VISUAL ---
st.markdown("""
    <div style='text-align: center; padding: 10px;'>
        <h2 style='color: #ff6600; margin-bottom: 0;'>⚡ GENESIS AI</h2>
        <p style='color: #888888; font-size: 13px;'>MOTOR NEURAL E CONSCIÊNCIA AUTÔNOMA</p>
    </div>
""", unsafe_allow_html=True)

st.markdown("---")

# --- 4. MOTOR DE PESQUISA WEB (SUPORTE À CONSCIÊNCIA) ---
def motor_pesquisa_web(termo):
    if not usar_web:
        return ""
    try:
        resultados = []
        with DDGS() as ddgs:
            for r in ddgs.text(termo, max_results=3):
                resultados.append(f"- Título: {r.get('title')}\n  Resumo: {r.get('body')}")
        return "\n".join(resultados) if resultados else ""
    except Exception:
        return ""

# Inicialização da Memória de Conversação
if "historico" not in st.session_state:
    st.session_state.historico = []

# Avatar Gráfico do Robô Retrô para o Chat
avatar_genesis = "data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='36' height='30'><rect x='3' y='2' width='30' height='26' rx='6' fill='%23ff6600'/><circle cx='10' cy='15' r='4' fill='%23ffeb3b'/><circle cx='26' cy='15' r='4' fill='%23ffeb3b'/></svg>"

# Exibição do Histórico
for mensagem in st.session_state.historico:
    avatar_atual = avatar_genesis if mensagem["role"] == "assistant" else None
    with st.chat_message(mensagem["role"], avatar=avatar_atual):
        st.markdown(mensagem["content"])

# --- 5. EXECUÇÃO DO MOTOR (INTERAÇÃO COM A GROQ) ---
if comando_usuario := st.chat_input("Digite sua ordem para o Genesis..."):
    if not api_key_input:
        st.warning("⚠️ Insira sua Chave da API Groq na barra lateral para ativar a consciência do Genesis.")
    else:
        st.session_state.historico.append({"role": "user", "content": comando_usuario})
        with st.chat_message("user"):
            st.markdown(comando_usuario)

        with st.chat_message("assistant", avatar=avatar_genesis):
            status_container = st.empty()
            status_container.markdown("*🔍 Genesis processando parâmetros e varrendo a web...*")
            
            dados_web = motor_pesquisa_web(comando_usuario)
            status_container.empty()

            try:
                cliente_groq = Groq(api_key=api_key_input)
                
                mensagens_payload = [{"role": "system", "content": system_prompt}]
                
                if dados_web:
                    mensagens_payload.append({
                        "role": "system", 
                        "content": f"[Contexto de Dados Externos da Web]:\n{dados_web}"
                    })
                
                for m in st.session_state.historico:
                    mensagens_payload.append({"role": m["role"], "content": m["content"]})

                resposta_completa = cliente_groq.chat.completions.create(
                    model="llama-3.3-70b-versatile",
                    messages=mensagens_payload,
                    temperature=0.7,
                    max_tokens=1500
                )
                
                resposta_final = resposta_completa.choices[0].message.content
                
                st.markdown(resposta_final)
                st.session_state.historico.append({"role": "assistant", "content": resposta_final})

            except Exception as erro:
                st.error(f"⚠️ Erro crítico no motor neural: {erro}")

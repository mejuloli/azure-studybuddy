"""StudyBuddy — Assistente de estudos com LLMs."""

from datetime import datetime
from html import escape

import streamlit as st
from dotenv import load_dotenv

from demo import demo_response
from llm import (
    ConfigurationError,
    generate,
    generate_local,
    is_configured,
)

load_dotenv()

st.set_page_config(
    page_title="StudyBuddy — Seu espaço de estudos",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────
# DESIGN SYSTEM
# ─────────────────────────────────────────────

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

:root {
    --bg: #F7F6F2;
    --navy: #252D45;
    --muted: #717989;
    --peach: #E9B791;
    --border: #E6E5E0;
}

html, body,
[class*="css"],
[data-testid="stApp"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background: var(--bg);
    color: var(--navy);
}

.block-container {
    max-width: 1100px;
    padding-top: 2.5rem;
    padding-bottom: 4rem;
}

h1, h2, h3 {
    font-family: 'Plus Jakarta Sans', sans-serif;
    letter-spacing: -0.035em;
    color: var(--navy);
}

[data-testid="stSidebar"] {
    background: #FFFFFF;
    border-right: 1px solid var(--border);
}

[data-testid="stSidebar"] .block-container {
    padding-top: 2rem;
}

[data-testid="stForm"] {
    background: #FFFFFF;
    border: 1px solid var(--border);
    border-radius: 20px;
    padding: 1.2rem 1.5rem 1.5rem;
}

.stTextArea textarea {
    border-radius: 12px;
    border: 1px solid #DFE2E7;
    background: #FCFCFA;
    color: #252D45;
    font-size: 0.98rem;
    line-height: 1.75;
}

.stTextArea textarea:focus {
    border-color: #8790AC;
    box-shadow: 0 0 0 2px #8790AC20;
}

div.stButton > button[kind="primary"],
div.stFormSubmitButton > button[kind="primary"] {
    background: #252D45;
    border: 1px solid #252D45;
    color: #FFFFFF;
    border-radius: 11px;
    font-weight: 700;
    min-height: 48px;
}

div.stButton > button[kind="primary"]:hover,
div.stFormSubmitButton > button[kind="primary"]:hover {
    background: #39435F;
    border-color: #39435F;
    color: #FFFFFF;
}

div.stButton > button:not([kind="primary"]) {
    border-radius: 10px;
}

[data-testid="stMetric"] {
    background: #FFFFFF;
    padding: 1rem;
    border: 1px solid var(--border);
    border-radius: 14px;
}

.brand {
    display: flex;
    align-items: center;
    gap: 12px;
    margin-bottom: 24px;
}

.brand-mark {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    background: #252D45;
    color: white;
    border-radius: 13px;
    width: 44px;
    height: 44px;
    font-size: 23px;
}

.brand-title {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 21px;
    font-weight: 800;
    letter-spacing: -1px;
    color: #252D45;
}

.brand-subtitle {
    font-size: 10px;
    letter-spacing: 1.1px;
    color: #89909B;
    font-weight: 700;
}

.hero {
    background: #252D45;
    border-radius: 24px;
    padding: 40px 42px;
    margin-bottom: 24px;
    color: white;
    position: relative;
    overflow: hidden;
}

.hero:after {
    content: "";
    position: absolute;
    right: 35px;
    top: -72px;
    font-size: 280px;
    color: rgba(255,255,255,0.045);
    pointer-events: none;
}

.hero-eyebrow {
    color: #E9B791;
    font-size: 11px;
    letter-spacing: 2px;
    font-weight: 800;
    margin-bottom: 12px;
}

.hero h1 {
    color: #FFFFFF;
    font-size: clamp(29px, 4vw, 44px);
    line-height: 1.18;
    margin: 0 0 15px;
    letter-spacing: -2px;
}

.hero p {
    color: #D1D6E1;
    font-size: 15px;
    max-width: 560px;
    line-height: 1.7;
    margin: 0;
}

.feature {
    background: #FFFFFF;
    border: 1px solid #E6E5E0;
    border-radius: 17px;
    padding: 20px;
    min-height: 145px;
}

.feature-icon {
    font-size: 25px;
    margin-bottom: 12px;
}

.feature-title {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-weight: 800;
    color: #252D45;
    margin-bottom: 5px;
    font-size: 15px;
}

.feature-desc {
    font-size: 12px;
    line-height: 1.5;
    color: #737C8B;
}

.section-title {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 20px;
    font-weight: 800;
    color: #252D45;
    margin: 28px 0 14px;
}

.result-card {
    background: #FFFFFF;
    border: 1px solid #E6E5E0;
    border-radius: 18px;
    padding: 20px 24px;
}

.status {
    border-radius: 9px;
    padding: 10px 13px;
    background: #F1F4F1;
    color: #42684D;
    font-size: 13px;
    font-weight: 600;
    margin-top: 12px;
}

.footer-note {
    color: #9196A0;
    font-size: 12px;
    text-align: center;
    padding: 25px 0 10px;
}

@media (max-width: 700px) {
    .block-container {
        padding-top: 1rem;
    }

    .hero {
        padding: 28px 24px;
    }

    .hero h1 {
        letter-spacing: -1px;
    }

    [data-testid="stForm"] {
        padding: 12px;
    }
}

/* STUDYBUDDY THEME FIX */

[data-testid="stHeader"] {
    background: #F7F6F2 !important;
}

[data-testid="stSidebar"] {
    background: #FFFFFF !important;
}

[data-testid="stSidebar"] label,
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] span,
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] {
    color: #252D45;
}

[data-testid="stWidgetLabel"] p,
[data-testid="stRadio"] label p,
[data-testid="stTextArea"] label p {
    color: #252D45 !important;
}

[data-testid="stMetricLabel"] p {
    color: #717989 !important;
}

[data-testid="stMetricValue"] {
    color: #252D45 !important;
}

[data-testid="stForm"] {
    background: #FFFFFF !important;
}

[data-testid="stFormSubmitButton"] button,
[data-testid="stFormSubmitButton"] button[kind="primary"] {
    background: #252D45 !important;
    border-color: #252D45 !important;
    color: #FFFFFF !important;
}

[data-testid="stFormSubmitButton"] button:hover {
    background: #39435F !important;
    border-color: #39435F !important;
}

[data-testid="stTextArea"] textarea {
    background: #FCFCFA !important;
    color: #252D45 !important;
    border: 1px solid #DEE1E6 !important;
    border-radius: 12px !important;
}

[data-testid="stTextArea"] textarea:focus {
    border-color: #8790AC !important;
    outline: none !important;
    box-shadow: 0 0 0 2px #8790AC30 !important;
}

[data-testid="stRadio"] [role="radiogroup"] {
    color: #252D45 !important;
}

[data-testid="stRadio"] input {
    accent-color: #252D45;
}

[data-testid="stSidebar"] .stCaption,
[data-testid="stSidebar"] [data-testid="stCaptionContainer"] {
    color: #717989 !important;
}


/* EDITORIAL REFINEMENT */

.brand-mark {
    font-family: Georgia, serif !important;
    font-size: 19px !important;
    font-weight: 600 !important;
    letter-spacing: -1px !important;
}

.hero:after {
    display: none !important;
}

.hero-eyebrow {
    font-size: 10px !important;
    letter-spacing: 2.3px !important;
    font-weight: 600 !important;
}

.hero h1 {
    font-family: Georgia, "Times New Roman", serif !important;
    font-weight: 400 !important;
    letter-spacing: -1.5px !important;
    line-height: 1.16 !important;
}

.feature-icon {
    font-family: "DM Sans", sans-serif !important;
    font-size: 11px !important;
    letter-spacing: 1.8px !important;
    font-weight: 700 !important;
    color: #AA8C73 !important;
    margin-bottom: 23px !important;
}

.feature-title {
    font-size: 17px !important;
    letter-spacing: -0.4px !important;
}

.feature {
    border-radius: 10px !important;
    box-shadow: none !important;
}

.section-title {
    font-family: Georgia, "Times New Roman", serif !important;
    font-size: 25px !important;
    font-weight: 400 !important;
    letter-spacing: -0.7px !important;
}

[data-testid="stForm"] {
    border-radius: 12px !important;
}

[data-testid="stFormSubmitButton"] button {
    border-radius: 7px !important;
    letter-spacing: 0.2px !important;
}

</style>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────
# ESTADO DA APLICAÇÃO
# ─────────────────────────────────────────────

if "history" not in st.session_state:
    st.session_state.history = []


# ─────────────────────────────────────────────
# SIDEBAR
# ─────────────────────────────────────────────

with st.sidebar:
    st.markdown("""
    <div class="brand">
        <div class="brand-mark">sb.</div>
        <div>
            <div class="brand-title">studybuddy.</div>
            <div class="brand-subtitle">YOUR AI STUDY SPACE</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.caption("PREFERÊNCIAS")
    provider = st.radio(
        "Modelo de inteligência artificial",
        [
            "Ollama (local)",
            "Demonstração",
            "Azure OpenAI",
        ],
        index=0,
    )

    if provider == "Ollama (local)":
        st.markdown(
            '<div class="status">● Llama 3.2 · Modelo local</div>',
            unsafe_allow_html=True,
        )
        st.caption("Executado no seu computador, sem custo de API.")

    elif provider == "Azure OpenAI":
        if is_configured():
            st.success("Configuração Azure preenchida")
        else:
            st.warning("Azure não configurado")

    else:
        st.info("Modo demonstração — sem IA real.")

    st.divider()

    st.caption("SUA ATIVIDADE")
    st.metric(
        "Respostas geradas nesta sessão",
        len(st.session_state.history),
    )

    if st.session_state.history:
        if st.button(
            "Limpar histórico",
            use_container_width=True,
        ):
            st.session_state.history = []
            st.rerun()

    st.divider()
    st.caption("StudyBuddy · Projeto educacional")
    st.caption("Python / Streamlit / Ollama / Azure")


# ─────────────────────────────────────────────
# HERO
# ─────────────────────────────────────────────

st.markdown("""
<div class="hero">
    <div class="hero-eyebrow">
        THE STUDY JOURNAL — Nº 001
    </div>
    <h1>Aprender pode ser<br>mais simples.</h1>
    <p>
        Transforme suas anotações em resumos, explicações
        e perguntas com a ajuda da inteligência artificial.
        Tudo no seu ritmo.
    </p>
</div>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────
# FUNCIONALIDADES
# ─────────────────────────────────────────────

a, b, c = st.columns(3, gap="medium")

features = [
    (
        a, "01 / 03", "Resumir",
        "Extraia as ideias principais de um conteúdo."
    ),
    (
        b, "02 / 03", "Explicar",
        "Entenda assuntos complexos de forma simples."
    ),
    (
        c, "03 / 03", "Criar perguntas",
        "Pratique e teste seus conhecimentos."
    ),
]

for column, icon, name, description in features:
    with column:
        st.markdown(
            f"""
            <div class="feature">
                <div class="feature-icon">{icon}</div>
                <div class="feature-title">{name}</div>
                <div class="feature-desc">{description}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )



# AUTOMATION FEATURE
st.markdown("""
<div style="
    background: #F0EDE6;
    border: 1px solid #DED9CE;
    border-radius: 10px;
    padding: 22px 25px;
    margin-top: 22px;
">
    <div style="
        font-size: 10px;
        letter-spacing: 2px;
        color: #957D68;
        margin-bottom: 12px;
    ">
        04 / AUTOMATION LAB
    </div>
    <div style="
        font-family: Georgia, serif;
        font-size: 25px;
        color: #252D45;
        margin-bottom: 8px;
    ">
        Da ideia ao fluxo de trabalho.
    </div>
    <div style="
        font-size: 13px;
        color: #666C78;
        line-height: 1.7;
    ">
        Descreva um processo e use a opção
        Planejar automação para explorar etapas,
        regras de negócio e possíveis integrações.
    </div>
</div>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# ÁREA DE ESTUDO
# ─────────────────────────────────────────────

st.markdown(
    '<div class="section-title">Seu espaço de estudo</div>',
    unsafe_allow_html=True,
)

example = (
    "Uma API REST permite a comunicação entre sistemas "
    "por meio de requisições HTTP. GET consulta recursos "
    "e POST cria recursos. As respostas podem conter "
    "dados em JSON."
)

with st.form("study_form"):
    task = st.radio(
        "O que vamos fazer hoje?",
        ["Resumir", "Explicar", "Criar perguntas", "Planejar automação"],
        horizontal=True,
    )

    content = st.text_area(
        "Cole o conteúdo que você quer estudar",
        value=example,
        height=190,
        max_chars=10000,
        placeholder="Digite suas anotações aqui...",
    )

    submitted = st.form_submit_button(
        "Gerar resposta",
        type="primary",
        use_container_width=True,
    )


# ─────────────────────────────────────────────
# GERAÇÃO
# ─────────────────────────────────────────────

if submitted:
    if not content.strip():
        st.warning("Insira um texto para começar.")
    else:
        try:
            if provider == "Demonstração":
                answer = demo_response(task, content)

            elif provider == "Ollama (local)":
                with st.spinner(
                    "O Llama 3.2 está preparando sua resposta..."
                ):
                    answer = generate_local(task, content)

            else:
                with st.spinner(
                    "Consultando Azure OpenAI..."
                ):
                    answer = generate(task, content)

            st.session_state.history.insert(
                0,
                {
                    "task": task,
                    "content": content,
                    "answer": answer,
                    "provider": provider,
                    "time": datetime.now().strftime("%H:%M"),
                },
            )

        except ConfigurationError as error:
            st.error(str(error))

        except Exception as error:
            st.error("Não foi possível gerar sua resposta.")
            st.caption(
                f"{type(error).__name__}: {error}"
            )


# ─────────────────────────────────────────────
# RESULTADO E HISTÓRICO
# ─────────────────────────────────────────────

if st.session_state.history:
    st.markdown(
        '<div class="section-title">Sua última resposta</div>',
        unsafe_allow_html=True,
    )

    latest = st.session_state.history[0]

    with st.container(border=True):
        st.caption(
            f"{latest['task']} · {latest['provider']} "
            f"· {latest['time']}"
        )
        st.markdown(latest["answer"])

        st.download_button(
            "↓ Exportar resposta",
            data=latest["answer"],
            file_name="studybuddy-resposta.txt",
            mime="text/plain",
        )

    if len(st.session_state.history) > 1:
        st.markdown(
            '<div class="section-title">Histórico de estudos</div>',
            unsafe_allow_html=True,
        )

        for index, item in enumerate(
            st.session_state.history[1:],
            start=1,
        ):
            title = (
                f"{item['task']} · {item['time']} "
                f"· {item['provider']}"
            )

            with st.expander(title):
                st.caption("Texto original")
                st.write(item["content"])

                st.divider()

                st.caption("Resposta")
                st.markdown(item["answer"])

                st.download_button(
                    "↓ Exportar",
                    data=item["answer"],
                    file_name=f"studybuddy-{index}.txt",
                    mime="text/plain",
                    key=f"download_{index}",
                )

else:
    st.info(
        "Seu resultado aparecerá aqui. "
        "Escolha uma tarefa e comece a estudar!"
    )

st.markdown("""
<div class="footer-note">
    Feito para aprender, experimentar e evoluir.
    <br>
    Evite inserir dados pessoais ou informações confidenciais.
</div>
""", unsafe_allow_html=True)

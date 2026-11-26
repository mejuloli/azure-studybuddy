# 📚 StudyBuddy — Assistente de estudos com Azure OpenAI

Aplicação introdutória em **Python + Streamlit + Azure OpenAI** para transformar anotações em resumos, explicações e perguntas de revisão.

> Projeto de estudo. O modo demonstração funciona sem conta Azure, mas **não utiliza IA**. Respostas reais de LLM exigem deployment, endpoint e chave válidos do Azure OpenAI e podem gerar custos.

## Funcionalidades

- Resumir textos em tópicos
- Explicar conteúdos de maneira didática
- Gerar 5 perguntas e gabarito para revisão
- Usar um modo demonstração local sem API
- Baixar resposta como `.txt`
- Não armazenar chave no código-fonte

## Tecnologias

`Python` · `Streamlit` · `Azure OpenAI` · `openai` SDK · `python-dotenv` · `unittest`

## Como rodar no Windows (PowerShell)

Abra a pasta deste projeto no VS Code e rode:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run app.py
```

Se o PowerShell impedir a ativação, você pode usar diretamente:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```

No Linux/WSL/macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

A aplicação abre normalmente em `http://localhost:8501`. **Sem configurar a Azure, deixe ativado o modo demonstração.**

## Como conectar ao Azure OpenAI

1. Tenha acesso a um recurso Azure OpenAI / Microsoft Foundry com um **modelo de chat implantado** (deployment).
2. Copie `.env.example` para `.env` na raiz do projeto.
3. Preencha `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_API_KEY` e `AZURE_OPENAI_DEPLOYMENT` com os valores do seu recurso. O deployment é o **nome do deployment**, que pode ser diferente do nome do modelo.
4. Confirme uma versão de API compatível com seu recurso; o exemplo usa `2024-10-21` para Chat Completions.
5. Reinicie o aplicativo e desative o modo demonstração na barra lateral.

**Atenção a custos:** ter login na Microsoft ou acesso ao Excel não significa ter créditos do Azure OpenAI. Verifique preço, cotas e permissões do recurso antes de gerar respostas. Nunca publique o `.env` no GitHub. Nunca coloque a chave em código executado pelo navegador.

A chamada real está em `llm.py`:

```python
client = AzureOpenAI(
    azure_endpoint=os.environ["AZURE_OPENAI_ENDPOINT"],
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    api_version=os.getenv("AZURE_OPENAI_API_VERSION", "2024-10-21"),
)
response = client.chat.completions.create(
    model=os.environ["AZURE_OPENAI_DEPLOYMENT"],
    messages=build_messages(task, content),
)
```

As opções de modelos e APIs evoluem. Essa implementação usa **Chat Completions** por ser simples para fins didáticos; outros projetos podem usar a **Responses API** do Azure OpenAI.

## Estrutura do projeto

```text
azure-studybuddy/
├── app.py                 # interface Streamlit
├── llm.py                 # cliente Azure OpenAI
├── prompts.py             # instruções para o modelo (prompts)
├── demo.py                # prévia sem IA
├── tests/
│   └── test_prompts.py    # testes básicos
├── .env.example           # modelo de configuração (sem credenciais reais)
├── .gitignore             # impede versionar .env e .venv
├── requirements.txt       # dependências
└── README.md              # este guia
```

## O que estudar em cada arquivo

1. **`app.py`**: componentes visuais, formulários e estado da interface.
2. **`prompts.py`**: papéis `system` e `user`, instruções e validação da entrada.
3. **`llm.py`**: variáveis de ambiente, autenticação, deployment, requisição e resposta.
4. **`demo.py`**: diferença entre resposta programada e resposta gerada por LLM.
5. **`tests/test_prompts.py`**: testes de comportamento sem gastar tokens.

### Conceitos importantes

- **LLM:** modelo de linguagem grande, treinado para produzir e transformar texto.
- **Prompt:** instruções e contexto enviados ao modelo.
- **Deployment:** publicação de um modelo em um recurso Azure para que possa ser chamado pela API.
- **Token:** unidade usada para processar e cobrar parte das requisições de modelos.
- **Temperature:** parâmetro de amostragem que alguns modelos aceitam; não é usado aqui para maximizar a compatibilidade.
- **Hallucination:** resposta incorreta ou inventada pelo modelo; revise qualquer resultado importante.

## Testes

```bash
python -m unittest discover -s tests -v
```

## Como publicar no GitHub

```bash
git init
git add .
git commit -m "feat: criar assistente de estudos com Azure OpenAI"
git branch -M main
# Crie um repositório vazio no GitHub antes do próximo comando:
git remote add origin https://github.com/SEU-USUARIO/azure-studybuddy.git
git push -u origin main
```

Confira com `git status` se **`.env` não foi adicionado**. Se uma chave vazar, revogue-a e crie outra.

## Próximos desafios

- [ ] Adicionar histórico de perguntas com `st.session_state`
- [ ] Permitir upload de `.txt` sem armazenar os arquivos
- [ ] Adicionar limite de tokens e controle de gastos
- [ ] Incluir avaliação de respostas
- [ ] Criar uma API FastAPI para separar frontend e backend

## Referências oficiais

- [OpenAI Python SDK — Azure OpenAI](https://github.com/openai/openai-python#%EF%B8%8F-microsoft-azure-openai)
- [Microsoft Learn — Azure OpenAI no Python](https://learn.microsoft.com/en-us/azure/ai-services/openai/how-to/migration?tabs=python-new%2Cdalle-fix)
- [Streamlit Docs](https://docs.streamlit.io/)

---

Feito para aprendizado e portfólio. O aplicativo não inclui serviços Azure ou credenciais.


<!-- STUDYBUDDY_V1 -->

## StudyBuddy 1.0

Assistente de estudos construído em Python e Streamlit,
com interface editorial personalizada e integração com LLMs.

### Funcionalidades

- Resumo de anotações
- Explicação de conceitos
- Geração de perguntas de revisão
- Execução local de IA via Ollama
- Modo demonstração sem IA
- Integração opcional com Azure OpenAI
- Histórico temporário na sessão
- Exportação de respostas em TXT

### Stack

Python · Streamlit · Ollama · Llama 3.2 · OpenAI SDK

### Arquitetura

```text
Usuário
   |
   v
Interface Streamlit (app.py)
   |
   v
Engenharia de prompts (prompts.py)
   |
   v
Integração Python (llm.py)
   |
   +--> Ollama local --> Llama 3.2
   |
   +--> Azure OpenAI (opcional)
   |
   v
Resposta exibida na interface
```

### Executar localmente (Ubuntu/WSL)

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
ollama pull llama3.2:1b
python -m streamlit run app.py
```

O Ollama precisa estar em execução para utilizar o modelo local.

Acesse http://localhost:8501.

### Testes

```bash
python -m unittest discover -s tests -v
```

### Design

Interface desenvolvida com foco em UI/UX,
seguindo uma identidade editorial moderno-clássica.

- Tipografia com serifa para títulos
- Hierarquia visual e espaçamento
- Azul-marinho e tons neutros
- Elementos gráficos discretos
- Componentes personalizados em Streamlit

### Limitações

- Modelos de linguagem podem produzir informações incorretas.
- O histórico existe apenas durante a sessão.
- O modelo local requer memória e capacidade de processamento.
- Azure OpenAI exige configuração adicional e pode gerar custos.

### Autora

Julia Kamilly de Oliveira

GitHub: https://github.com/mejuloli


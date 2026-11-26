# StudyBuddy

**AI-powered study assistant and workflow planning tool.**

Aplicação desenvolvida com Python, Streamlit e modelos de
linguagem para apoiar estudos e explorar a automação de processos.

O projeto combina desenvolvimento de software, engenharia de
prompts, integração com LLMs e design de interfaces.

## Funcionalidades

- Resumir anotações e conteúdos
- Explicar conceitos de forma didática
- Gerar perguntas de revisão
- Planejar fluxos de automação a partir de processos descritos
- Identificar possíveis etapas, regras e conectores
- Consultar um LLM local pelo Ollama
- Exportar respostas para TXT
- Consultar o histórico temporário da sessão
- Utilizar Azure OpenAI opcionalmente, mediante configuração

## Tecnologias

- Python
- Streamlit
- Ollama e Llama 3.2
- OpenAI Python SDK
- Azure OpenAI (integração opcional)
- Git e GitHub
- unittest

## Arquitetura

```text
                  StudyBuddy
                      |
               Interface Streamlit
                      |
               Engenharia de prompts
                      |
                  Camada LLM
                      |
          +-----------+-----------+
          |                       |
      Ollama local            Azure OpenAI
      Llama 3.2              (opcional)
          |                       |
          +-----------+-----------+
                      |
              Resposta ao usuário
```

A interface e os prompts são separados da camada de integração,
facilitando a manutenção e a extensão do projeto.

## Executar localmente

Requisitos: Python 3, Ollama instalado e o modelo llama3.2:1b.

```bash
git clone https://github.com/mejuloli/azure-studybuddy.git
cd azure-studybuddy

python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt

ollama pull llama3.2:1b
python -m streamlit run app.py
```

Abra http://localhost:8501 e selecione Ollama (local).

O Ollama precisa estar em execução e acessível
em http://localhost:11434.

## Automation Lab

A função **Planejar automação** permite informar um
processo de negócio e solicitar uma proposta de fluxo.

Exemplo:

> Quando um cliente preencher um formulário,
> registrar a solicitação e avisar o responsável.

A IA propõe gatilhos, entradas, condições, etapas,
tratamento de erros e possíveis conectores.

**Importante:** a funcionalidade é um planejador assistido
por IA. Ela não cria nem executa fluxos reais no
Microsoft Power Automate. As sugestões exigem validação.

## Azure OpenAI

O projeto possui código para integração com Azure OpenAI.

Para utilizá-lo, é necessário configurar as variáveis
documentadas em `.env.example` e possuir um recurso
Azure compatível.

A integração Azure não foi validada em produção e pode
gerar cobranças conforme o uso.

Ollama é a opção recomendada para executar o projeto
localmente sem custos de API.

Nunca publique credenciais ou arquivos `.env`.

## Testes

```bash
python -m unittest discover -s tests -v
```

Os testes unitários validam prompts, regras de entrada
e a integração simulada com o cliente Ollama.

## Design

Interface desenvolvida com uma identidade editorial
moderno-clássica, combinando tipografia com serifa,
paleta neutra, azul-marinho e elementos minimalistas.

O objetivo foi equilibrar clareza, usabilidade
e uma identidade visual própria.

## Limitações

- O modelo pode produzir informações incorretas.
- O planejamento de automações não executa ações reais.
- O histórico é temporário e não usa banco de dados.
- O modelo local requer recursos do computador.
- A integração Azure exige configuração e pode ter custos.

## Próximos passos

- [ ] Adicionar visualização de fluxogramas
- [ ] Implementar persistência do histórico
- [ ] Explorar integração real com Power Automate
- [ ] Implementar avaliação de respostas
- [ ] Adicionar captura da interface ao README

## Autora

Julia Kamilly de Oliveira

Estudante de Sistemas de Informação na UTFPR.

[GitHub](https://github.com/mejuloli)

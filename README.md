# Lawyer Assistant - TJRJ Jurisprudence Scraper

Este é um agente construído em Python, utilizando [LangChain](https://python.langchain.com/) e [Playwright](https://playwright.dev/python/), projetado para auxiliar advogados na pesquisa automatizada de jurisprudências no Tribunal de Justiça do Rio de Janeiro (TJRJ), especificamente no sistema eproc.

O diferencial deste assistente é a sua **veracidade**. Ele não inventa processos (zero alucinação de dados), pois conta com uma ferramenta customizada de web scraping invisível (*headless browser*) que navega até o portal do TJRJ, realiza as buscas passadas pelo usuário, e fornece os dados judiciais reais como contexto para a resposta.

## Estrutura do Projeto

*   `agent.py`: O coração da aplicação. Define e executa o Agente do LangChain.
*   `tjrj_scraper.py`: Contém a definição da ferramenta (Tool) que automatiza a navegação no portal eproc do TJRJ.
*   `requirements.txt`: Lista de dependências Python necessárias para rodar o projeto.

## Como as Buscas São Feitas
No `agent.py`, podemos observar como uma tarefa iterativa é demandada pelo agente. Por exemplo, solicitar jurisprudências sobre:
1. "plantio de cannabis"
2. "importação de sementes"

O agente decide utilizar a ferramenta `search_tjrj_jurisprudence` para conduzir cada pesquisa no eproc, buscando casos reais e reais sentenças, para somente depois processar e apresentar as informações encontradas de forma legível.

## Pré-requisitos & Instalação (Windows)

1.  **Clone este repositório** ou navegue até a pasta do projeto:
    ```bash
    cd c:\Users\caiob\_pgms\gemini-projects\agents\lawyer_assistant
    ```

2.  **Crie e ative um ambiente virtual** (VENV):
    ```bash
    python -m venv venv
    .\venv\Scripts\Activate.ps1
    ```

3.  **Instale as Bibliotecas**:
    ```bash
    pip install -r requirements.txt
    ```

4.  **Instale os Navegadores do Playwright**:
    O Playwright exige que você baixe os binários de navegação.
    ```bash
    playwright install chromium
    ```

5.  **Configure as Variáveis de Ambiente**:
    Crie um arquivo `.env` na raiz da pasta `lawyer_assistant` contendo sua Chave de API do Google Gemini (ou de sua escolha, se modificar seu `agent.py`).
    ```env
    GOOGLE_API_KEY="AIzaSySuaChaveAqui"
    ```

## Utilização

Com o ambiente ativado e as chaves importadas, execute:

```bash
python agent.py
```

Você verá no console as tomadas de decisões do agente e os trechos de jurisprudências verdadeiras extraídas da web.

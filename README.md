# 🤖 EzzyIA

> Assistente virtual de terminal desenvolvido em Python com *LangChain*, **Groq** e *Tavily Search*.  

> Terminal-based virtual assistant built in Python using *LangChain**, *Groq*, and *Tavily Search*.

![Python](https://shields.io)
![LangChain](https://shields.io)
![Groq](https://shields.io)
![Tavily](https://shields.io)

---

## Português

### 📌 Sobre o projeto
A **EzzyIA** é um agente de IA simples que utiliza a ferramenta **Tavily** para realizar pesquisas na internet em tempo real e responder às suas perguntas diretamente pelo terminal.

Para evitar alucinações, o agente foi configurado via `system_prompt` para **não inventar respostas** — caso não saiba ou não encontre a informação na busca, ele responde de forma educada informando a limitação.

### 🛠️ Tecnologias utilizadas
- **Python 3.13**
- **LangChain** (`langchain`, `langchain-groq`, `langchain-tavily`)
- **Groq API** (modelo `openai/gpt-oss-20b`)
- **Tavily API** (utilizado para pesquisa na web)
- **python-dotenv** (gerenciamento de variáveis de ambiente)

### 🚀 Como executar

1. **Clone o repositório:**
   ```bash
   git clone https://github.com
   cd ezzy-ia
   ```

2. **Instale as dependências:**
   ```bash
   # Usando uv (recomendado)
   uv sync

   # Ou usando pip
   pip install langchain langchain-groq langchain-tavily python-dotenv
   ```

3. **Configure suas chaves de API:**
   Crie um arquivo `.env` na raiz do projeto com o seguinte conteúdo:
   ```env
   GROQ_API_KEY=sua_chave_da_groq_aqui
   TAVILY_API_KEY=sua_chave_da_tavily_aqui
   ```

4. **Inicie o assistente:**
   ```bash
   uv run agent_basico.py
   ```
   *(ou `python main.py`)*

---

## 🇺🇸 English

### 📌 About the project
**EzzyIA** is a simple AI agent equipped with the **Tavily** search tool to browse the internet in real time and answer your questions directly in the terminal.

To prevent hallucinations, the agent is configured via `system_prompt` to **never make up answers** — if it does not know or cannot find the information, it politely lets you know.

### 🛠️ Tech Stack
- **Python 3.10+**
- **LangChain** (`langchain`, `langchain-groq`, `langchain-tavily`)
- **Groq API** (`openai/gpt-oss-20b` model)
- **Tavily API** (web search)
- **python-dotenv** (environment variables)

### 🚀 How to run

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd ezzy-ia
   ```

2. **Install dependencies:**
   ```bash
   # Using uv (recommended)
   uv sync

   # Or using pip
   pip install langchain langchain-groq langchain-tavily python-dotenv
   ```

3. **Set up your API keys:**
   Create a `.env` file in the root directory with the following content:
   ```env
   GROQ_API_KEY=your_groq_api_key_here
   TAVILY_API_KEY=your_tavily_api_key_here
   ```

4. **Run the assistant:**
   ```bash
   uv run agent_basico.py
   ```
   *(or `python main.py`)*

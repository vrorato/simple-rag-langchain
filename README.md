# 📄 RAG – Consulta de Documentos de Seguro

Sistema de **Retrieval-Augmented Generation (RAG)** para consulta inteligente de documentos PDF de apólices de seguro (GTB Gold, Platinum e Standard). O usuário faz perguntas em linguagem natural e o sistema retorna respostas baseadas exclusivamente no conteúdo dos documentos.

---

## 🚀 Como funciona

1. **Carregamento de PDFs** — Os documentos de seguro são lidos com `PyPDFLoader`.
2. **Divisão em chunks** — O conteúdo é dividido em pedaços de 1000 caracteres com overlap de 100, usando `RecursiveCharacterTextSplitter`.
3. **Geração de embeddings** — Os chunks são convertidos em vetores com o modelo local `all-MiniLM-L6-v2` (HuggingFace), sem necessidade de API paga.
4. **Armazenamento vetorial** — Os embeddings são indexados no banco vetorial **FAISS** para busca semântica eficiente.
5. **Consulta** — Para cada pergunta, os 2 trechos mais relevantes são recuperados e enviados como contexto para o LLM.
6. **Resposta** — O modelo de linguagem (via **OpenRouter**) responde exclusivamente com base no conteúdo recuperado.

```
Pergunta → FAISS (busca semântica) → Trechos relevantes → LLM via OpenRouter → Resposta
```

---

## 🗂️ Estrutura do projeto

```
rag/
├── documentos/
│   ├── GTB_gold_Nov23.pdf
│   ├── GTB_platinum_Nov23.pdf
│   └── GTB_standard_Nov23.pdf
├── main_rag.py
├── .env
└── README.md
```

---

## ⚙️ Pré-requisitos

- Python 3.10+
- Conta gratuita no [OpenRouter](https://openrouter.ai) para obter a API key

---

## 🛠️ Instalação

### 1. Clone o repositório e entre na pasta

```bash
cd rag
```

### 2. Crie e ative o ambiente virtual

```bash
python -m venv .venv
.\.venv\Scripts\activate   # Windows
```

### 3. Instale as dependências

```bash
pip install langchain-openrouter langchain-community langchain-core langchain-text-splitters
pip install langchain-huggingface sentence-transformers
pip install faiss-cpu pypdf python-dotenv
```

---

## 🔑 Configuração

Crie um arquivo `.env` na raiz do projeto com sua chave do OpenRouter:

```env
OPEN_ROUTER_API_KEY="sk-or-v1-sua-chave-aqui"
```

> A chave pode ser obtida gratuitamente em [openrouter.ai/keys](https://openrouter.ai/keys).

---

## ▶️ Uso

Execute o script principal:

```bash
python main_rag.py
```

Para fazer sua própria pergunta, edite a última linha de `main_rag.py`:

```python
print(consulta_seguro("Qual é a cobertura para roubo no plano Gold?"))
```

---

## 📦 Dependências principais

| Pacote | Função |
|---|---|
| `langchain-openrouter` | Integração com modelos de linguagem via OpenRouter |
| `langchain-community` | Loaders de PDF e vetorstore FAISS |
| `langchain-huggingface` | Embeddings locais com sentence-transformers |
| `faiss-cpu` | Banco vetorial para busca semântica |
| `sentence-transformers` | Modelo `all-MiniLM-L6-v2` para embeddings |
| `pypdf` | Leitura de arquivos PDF |
| `python-dotenv` | Carregamento de variáveis de ambiente |

---

## 🤖 Modelo de linguagem

O sistema usa a API gratuita do **OpenRouter** para acessar LLMs. O modelo padrão é:

```
openai/gpt-oss-20b:free
```

Para trocar o modelo, altere a variável `model` em `main_rag.py`. Consulte os modelos gratuitos disponíveis em [openrouter.ai/models](https://openrouter.ai/models).

---

## 📝 Notas

- O modelo de embedding (`all-MiniLM-L6-v2`) é baixado automaticamente na primeira execução e armazenado em cache localmente.
- O sistema **não** utiliza a API da OpenAI — os embeddings são gerados localmente, sem custo.
- O LLM responde **apenas** com base no conteúdo dos PDFs carregados, evitando alucinações fora do escopo.

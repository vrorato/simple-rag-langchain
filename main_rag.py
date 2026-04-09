from langchain_openrouter import ChatOpenRouter
from langchain_community.document_loaders import PyPDFLoader
from langchain_community.vectorstores import FAISS
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_huggingface import HuggingFaceEmbeddings
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("OPEN_ROUTER_API_KEY")

# Initialize the OpenRouter client
# Using mistral-7b-instruct which has better free tier rate limits
model = ChatOpenRouter(
    api_key=api_key,
    model="openai/gpt-oss-20b:free",
    temperature=0.5
)

# Free local embeddings using sentence-transformers (no API key needed)
embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

files = [
    # include files here
]

documents = sum(
    [
        PyPDFLoader(file).load() for file in files
    ], []
)

text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=100).split_documents(documents)

data = FAISS.from_documents(text_splitter, embeddings).as_retriever(search_kwargs={"k": 2})

prompt_consulta_seguro = ChatPromptTemplate.from_messages(
    [
        ("system", "Responda usando exclusivamente o conteúdo fornecido."),
        ("user", "{query}\n\nContexto: \n{contexto}\n\nResposta:")
    ]
)

chain = prompt_consulta_seguro | model | StrOutputParser()

def consulta_seguro(pergunta: str):
    trechos = data.invoke(pergunta)
    contexto = "\n".join([trecho.page_content for trecho in trechos])
    return chain.invoke({"query": pergunta, "contexto": contexto})

print(consulta_seguro("Como devo proceder caso tenha um item roubado e tenha um cartão gold?"))
import os
from pathlib import Path
from langchain_community.document_loaders import TextLoader
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain.chains import create_retrieval_chain
from langchain_core.prompts import ChatPromptTemplate
from ..core.config import settings

os.environ["OPENAI_API_KEY"] = settings.OPENAI_API_KEY

class RAGService:
    def __init__(self):
        # Cargamos las preguntas frecuentes
        data_path = Path(__file__).parent.parent.parent / "data"
        loader = TextLoader(str(data_path / "preguntas_frecuentes.txt"))
        docs = loader.load()

        # Dividir texto en chunks
        #text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
        text_splitter = RecursiveCharacterTextSplitter(
            separators=[
                "\n\nPregunta:", "\nPregunta:", "Pregunta:", "\n\n", "\n", " "
            ],
            chunk_size=1200,
            chunk_overlap=0 # El texto es limpio
        )
        splits = text_splitter.split_documents(docs)

        self.vectorstore = FAISS.from_documents(documents=splits, embedding=OpenAIEmbeddings())

        # Crear la cadena de recuperación (Retrieval Chain)
        llm = ChatOpenAI(model="gpt-5-mini-2025-08-07", temperature=1)
        prompt = ChatPromptTemplate.from_template("""
        Responde la siguiente pregunta basándote únicamente en el contexto proporcionado.
        Si no sabes la respuesta, di que no tienes esa información.
        Contexto: {context}
        Pregunta: {input}
        """)
        question_answer_chain = create_stuff_documents_chain(llm, prompt)
        self.rag_chain = create_retrieval_chain(
            self.vectorstore.as_retriever(), 
            question_answer_chain
            )

    def ask(self, question: str) -> str:
        response = self.rag_chain.invoke({"input": question})
        print(response["answer"])
        return response["answer"]

rag_service = RAGService()
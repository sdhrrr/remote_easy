# rag_handler.py
import os
from langchain_community.document_loaders import TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_openai import ChatOpenAI
from langchain.chains import ConversationalRetrievalChain
from langchain.memory import ConversationBufferMemory

from dotenv import load_dotenv

load_dotenv()

class RAGHandler:
    def __init__(self, document_path):
        # --- 1. Load and Process Document ---
        loader = TextLoader(document_path)
        documents = loader.load()

        # --- 2. Split into Chunks ---
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000, 
            chunk_overlap=200
        )
        chunks = text_splitter.split_documents(documents)

        # --- 3. Create Embeddings & Vector Store ---
        embeddings = OpenAIEmbeddings()
        vectorstore = Chroma.from_documents(
            documents=chunks,
            embedding=embeddings
        )

        # --- 4. Create Retriever ---
        retriever = vectorstore.as_retriever(
            search_type="similarity",
            search_kwargs={"k": 3}
        )

        # --- 5. Create LLM ---
        llm = ChatOpenAI(model_name="gpt-3.5-turbo", temperature=0)

        # --- 6. Create Memory ---
        self.memory = ConversationBufferMemory(
            memory_key="chat_history",
            return_messages=True
        )

        # --- 7. Create Conversational Chain ---
        self.qa_chain = ConversationalRetrievalChain.from_llm(
            llm=llm,
            retriever=retriever,
            memory=self.memory
        )

    def ask_question(self, query):
        """
        Asks a question to the QA chain and returns the answer.
        The history is managed automatically by the memory object.
        """
        result = self.qa_chain.invoke({"question": query})
        return result["answer"]

    def generate_notes(self):
        """
        Generates a summary of the meeting.
        This is a standalone action and should not affect the main conversation history.
        We can use a separate, simple chain for this if we want to keep the main memory clean.
        For now, we'll just ask a question to the existing chain.
        """
        notes_prompt = "Summarize the key decisions, action items, and deadlines from the meeting."
        # We invoke the chain directly to avoid polluting the memory with this request
        result = self.qa_chain.invoke({"question": notes_prompt})
        return result["answer"]

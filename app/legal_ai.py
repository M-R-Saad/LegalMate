import streamlit as st
from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.llms import LlamaCpp
import os

class BangladeshLegalAI:
    def __init__(self):
        self.vector_store = None
        self.embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-mpnet-base-v2")
        
    def add_legal_documents(self, documents):
        """Add legal documents to the knowledge base"""
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200
        )
        texts = text_splitter.split_documents(documents)
        
        self.vector_store = Chroma.from_documents(
            documents=texts,
            embedding=self.embeddings,
            persist_directory="./legal_db"
        )
    
    def ask_legal_question(self, question):
        """Answer legal questions based on stored laws"""
        if self.vector_store:
            docs = self.vector_store.similarity_search(question, k=3)
            # Combine relevant documents and generate answer
            context = "\n\n".join([doc.page_content for doc in docs])
            answer = self._generate_answer(question, context)
            return answer, docs
        return "Knowledge base not initialized", []
    
    def _generate_answer(self, question, context):
        """Simple answer generation (will be enhanced with LLM later)"""
        return f"Based on Bangladeshi laws: {context[:500]}..."

# Initialize the AI system
legal_ai = BangladeshLegalAI()
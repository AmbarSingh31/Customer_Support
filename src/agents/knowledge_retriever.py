import chromadb
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
import json
import os
from dotenv import load_dotenv
from src.utils.config_loader import ConfigLoader

load_dotenv()

class KnowledgeRetriever:
    def __init__(self):
        embedding_model = ConfigLoader.get_embeddings_model()
        self.embeddings = HuggingFaceEmbeddings(model_name=embedding_model)
        self.vectorstore = self._load_knowledge_base()

    def _load_knowledge_base(self):
        with open("src/data/knowledge_base.json", "r") as f:
            kb_data = json.load(f)

        documents = []
        metadatas = []
        for item in kb_data:
            documents.append(item["content"])
            metadatas.append({"id": item["id"], "title": item["title"], "tags": ",".join(item["tags"])})

        vectorstore = Chroma.from_texts(documents, self.embeddings, metadatas=metadatas)
        return vectorstore

    def retrieve_knowledge(self, query, k=5):
        retriever = self.vectorstore.as_retriever(search_kwargs={"k": k})
        docs = retriever.invoke(query)
        return [{"content": doc.page_content, "metadata": doc.metadata} for doc in docs]
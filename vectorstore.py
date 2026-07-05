import os

from langchain_community.document_loaders import TextLoader
from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

from config import RESUME_FOLDER, CHROMA_DB_PATH


embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)


def load_resumes():
    """
    Load all resumes from the resumes folder.
    """

    documents = []

    for file in os.listdir(RESUME_FOLDER):
        if file.endswith(".txt"):
            path = os.path.join(RESUME_FOLDER, file)

            loader = TextLoader(path, encoding="utf-8")

            documents.extend(loader.load())

    return documents


def create_vectorstore():
    """
    Create ChromaDB from resumes.
    """

    docs = load_resumes()

    vectorstore = Chroma.from_documents(
        documents=docs,
        embedding=embedding_model,
        persist_directory=CHROMA_DB_PATH
    )

    return vectorstore


def load_vectorstore():
    """
    Load existing ChromaDB.
    """

    return Chroma(
        persist_directory=CHROMA_DB_PATH,
        embedding_function=embedding_model
    )
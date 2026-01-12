from pathlib import Path
from langchain_chroma import Chroma
from src.embeddings import get_embeddings
from src.config import VECTORSTORE_PATH, COLLECTION_NAME


def create_vectorstore(documents):
    persist_dir = Path(VECTORSTORE_PATH)
    persist_dir.mkdir(parents=True, exist_ok=True)

    embeddings = get_embeddings()

    vectorstore = Chroma.from_documents(
        documents=documents,
        embedding=embeddings,
        persist_directory=str(persist_dir),
        collection_name=COLLECTION_NAME,
    )

    print(f"Vector store saved to: {persist_dir}")

    return vectorstore


def load_vectorstore():
    persist_dir = Path(VECTORSTORE_PATH)

    if not persist_dir.exists():
        raise FileNotFoundError("Vector store not found. Run 'python ingest.py' first.")

    embeddings = get_embeddings()

    return Chroma(
        persist_directory=str(persist_dir),
        embedding_function=embeddings,
        collection_name=COLLECTION_NAME,
    )

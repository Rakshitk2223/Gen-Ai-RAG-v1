from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from src.config import PDF_DIRECTORY, CHUNK_SIZE, CHUNK_OVERLAP


def load_and_split_documents():
    doc_dir = Path(PDF_DIRECTORY)

    if not doc_dir.exists():
        raise FileNotFoundError(f"Directory not found: {PDF_DIRECTORY}")

    pdf_files = list(doc_dir.glob("*.pdf"))
    txt_files = list(doc_dir.glob("*.txt"))
    md_files = list(doc_dir.glob("*.md"))

    all_files = pdf_files + txt_files + md_files

    if not all_files:
        raise ValueError(f"No documents found in {PDF_DIRECTORY}")

    print(f"[1/3] Found {len(all_files)} document(s) to process")
    print(f"      - PDFs: {len(pdf_files)}")
    print(f"      - Text files: {len(txt_files)}")
    print(f"      - Markdown files: {len(md_files)}")

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        separators=["\n\n", "\n", ". ", " ", ""],
    )

    all_chunks = []

    print("[2/3] Processing documents...")

    for i, file_path in enumerate(all_files, 1):
        progress = int((i / len(all_files)) * 100)
        print(f"      [{progress:3d}%] {file_path.name}")

        if file_path.suffix == ".pdf":
            loader = PyPDFLoader(str(file_path))
        else:
            loader = TextLoader(str(file_path))

        pages = loader.load()

        for page in pages:
            page.metadata["source_file"] = file_path.name

        chunks = text_splitter.split_documents(pages)
        all_chunks.extend(chunks)

        print(f"             -> {len(chunks)} chunks")

    print(f"\n[2/3] Complete!")
    print(f"      - Documents processed: {len(all_files)}")
    print(f"      - Total chunks: {len(all_chunks)}")

    return all_chunks

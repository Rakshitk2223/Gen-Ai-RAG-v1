#!/usr/bin/env python3
import time
from src.document_loader import load_and_split_documents
from src.vectorstore import create_vectorstore


def main():
    print()
    print("=" * 50)
    print("  IndeIT Support - Document Ingestion")
    print("=" * 50)
    print()

    start_time = time.time()

    try:
        documents = load_and_split_documents()

        print()
        print("[3/3] Creating vector store...")
        print("      This may take a minute...")

        create_vectorstore(documents)

        elapsed = time.time() - start_time

        print()
        print("=" * 50)
        print("  READY!")
        print("=" * 50)
        print(f"  Time taken: {elapsed:.1f} seconds")
        print()
        print("  Next step: streamlit run app.py")
        print("=" * 50)
        print()

    except FileNotFoundError as e:
        print(f"\n[ERROR] {e}")
        print("        Please add PDF files to data/policies/")
    except ValueError as e:
        print(f"\n[ERROR] {e}")
    except Exception as e:
        print(f"\n[ERROR] {e}")


if __name__ == "__main__":
    main()

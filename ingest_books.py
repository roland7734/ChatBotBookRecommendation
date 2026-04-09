import chromadb
from dotenv import load_dotenv
from openai import OpenAI

from books_data import BOOKS, build_search_text

load_dotenv()

EMBEDDING_MODEL = "text-embedding-3-small"
COLLECTION_NAME = "book_summaries"
CHROMA_PATH = "./chroma_db"


def main() -> None:
    openai_client = OpenAI()
    chroma_client = chromadb.PersistentClient(path=CHROMA_PATH)


    chroma_client.delete_collection(name=COLLECTION_NAME)

    collection = chroma_client.get_or_create_collection(name=COLLECTION_NAME)

    documents: list[str] = [build_search_text(book) for book in BOOKS]
    ids: list[str] = [f"book_{i}" for i in range(len(BOOKS))]
    metadatas: list[dict[str, str]] = [
        {
            "title": book["title"],
            "author": book["author"],
            "themes": ", ".join(book["themes"]),
        }
        for book in BOOKS
    ]

    embedding_response = openai_client.embeddings.create(
        model=EMBEDDING_MODEL,
        input=documents,
    )
    embeddings: list[list[float]] = [item.embedding for item in embedding_response.data]

    collection.add(
        ids=ids,
        documents=documents,
        metadatas=metadatas,
        embeddings=embeddings,
    )

    print(f"Am încărcat {len(documents)} cărți în colecția '{COLLECTION_NAME}'.")


if __name__ == "__main__":
    main()
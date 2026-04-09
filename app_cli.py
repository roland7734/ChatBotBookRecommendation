import json
from typing import Any, TypedDict

import chromadb
from dotenv import load_dotenv
from openai import OpenAI

from books_data import get_summary_by_title

load_dotenv()

CHAT_MODEL = "gpt-4.1-mini"
EMBEDDING_MODEL = "text-embedding-3-small"
COLLECTION_NAME = "book_summaries"
CHROMA_PATH = "./chroma_db"


class Candidate(TypedDict):
    title: str
    author: str
    themes: str
    document: str
    distance: float


class ToolArgs(TypedDict):
    title: str


TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_summary_by_title",
            "description": "Returnează rezumatul complet pentru titlul exact al unei cărți din baza locală.",
            "strict": True,
            "parameters": {
                "type": "object",
                "properties": {
                    "title": {
                        "type": "string",
                        "description": "Titlul exact al cărții, de exemplu 'The Hobbit'."
                    }
                },
                "required": ["title"],
                "additionalProperties": False
            }
        }
    }
]


def embed_query(client: OpenAI, text: str) -> list[float]:
    response = client.embeddings.create(
        model=EMBEDDING_MODEL,
        input=text,
    )
    return response.data[0].embedding


def retrieve_candidates(
    client: OpenAI,
    collection: Any,
    user_query: str,
    n_results: int = 3,
) -> list[Candidate]:
    query_embedding = embed_query(client, user_query)

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=n_results,
        include=["documents", "metadatas", "distances"],
    )

    ids = results["ids"][0]
    documents = results["documents"][0]
    metadatas = results["metadatas"][0]
    distances = results["distances"][0]

    candidates: list[Candidate] = []

    for i in range(len(ids)):
        metadata = metadatas[i] or {}
        title = str(metadata.get("title", "")).strip()

        if not title:
            continue

        document = documents[i] or ""
        distance = distances[i] if distances[i] is not None else 0.0

        candidates.append(
            {
                "title": title,
                "author": str(metadata.get("author", "")),
                "themes": str(metadata.get("themes", "")),
                "document": str(document),
                "distance": float(distance),
            }
        )

    return candidates


def build_context(candidates: list[Candidate]) -> str:
    blocks: list[str] = []

    for idx, item in enumerate(candidates, start=1):
        blocks.append(
            f"[{idx}]\n"
            f"Title: {item['title']}\n"
            f"Author: {item['author']}\n"
            f"Themes: {item['themes']}\n"
            f"Retrieved text:\n{item['document']}\n"
            f"Distance: {item['distance']:.4f}"
        )

    return "\n\n".join(blocks)


def parse_tool_arguments(raw_args: str) -> ToolArgs:
    try:
        data = json.loads(raw_args)
    except json.JSONDecodeError as exc:
        raise ValueError(
            f"Argumentele tool-ului nu sunt JSON valid: {raw_args}"
        ) from exc

    title = data.get("title")
    if not isinstance(title, str) or not title.strip():
        raise ValueError(f"Tool-ul nu a primit un titlu valid: {data}")

    return {"title": title.strip()}


def ask_smart_librarian(user_query: str) -> str:
    openai_client = OpenAI()
    chroma_client = chromadb.PersistentClient(path=CHROMA_PATH)

    try:
        collection = chroma_client.get_collection(name=COLLECTION_NAME)
    except Exception as exc:
        raise RuntimeError(
            "Nu găsesc colecția Chroma. Rulează mai întâi: python ingest_books.py"
        ) from exc

    candidates = retrieve_candidates(openai_client, collection, user_query, n_results=3)

    if not candidates:
        return "Nu am găsit nicio potrivire în baza vectorială."

    context = build_context(candidates)

    messages = [
        {
            "role": "system",
            "content": (
                "Ești Smart Librarian.\n"
                "Primești câteva cărți candidate extrase prin RAG dintr-un vector store.\n"
                "Alege EXACT o singură carte dintre candidatele primite.\n"
                "Nu inventa titluri noi și nu alege în afara contextului.\n"
                "Mai întâi decide titlul cel mai potrivit pentru cererea utilizatorului.\n"
                "Apoi apelează tool-ul get_summary_by_title cu titlul exact ales.\n"
                "După ce primești rezultatul tool-ului, răspunde în română în formatul:\n\n"
                "Recomandare: <titlu> — <2-3 propoziții despre de ce se potrivește>\n\n"
                "Rezumat complet:\n"
                "<rezumatul întors de tool>\n"
            ),
        },
        {
            "role": "user",
            "content": (
                f"Cererea utilizatorului este:\n{user_query}\n\n"
                f"Candidatele găsite în baza RAG sunt:\n{context}"
            ),
        },
    ]

    first_response = openai_client.chat.completions.create(
        model=CHAT_MODEL,
        messages=messages,
        tools=TOOLS,
        tool_choice="required",
        parallel_tool_calls=False,
        temperature=0.2,
    )

    first_message = first_response.choices[0].message

    if not first_message.tool_calls:
        return first_message.content or "Modelul nu a returnat niciun tool call."

    messages.append(
        {
            "role": "assistant",
            "content": first_message.content or "",
            "tool_calls": [
                {
                    "id": tc.id,
                    "type": "function",
                    "function": {
                        "name": tc.function.name,
                        "arguments": tc.function.arguments,
                    },
                }
                for tc in first_message.tool_calls
            ],
        }
    )

    found_summary_tool = False

    for tool_call in first_message.tool_calls:
        if tool_call.function.name != "get_summary_by_title":
            continue

        found_summary_tool = True
        args = parse_tool_arguments(tool_call.function.arguments)
        tool_result = get_summary_by_title(args["title"])

        messages.append(
            {
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": tool_result,
            }
        )

    if not found_summary_tool:
        return "Modelul nu a apelat tool-ul corect."

    final_response = openai_client.chat.completions.create(
        model=CHAT_MODEL,
        messages=messages,
        temperature=0.3,
    )

    return final_response.choices[0].message.content or "Nu am primit răspuns final."


def main() -> None:
    print("Smart Librarian CLI")
    print("Scrie 'exit' pentru a ieși.\n")

    while True:
        user_query = input("Tu: ").strip()

        if user_query.lower() in {"exit", "quit", "q"}:
            print("La revedere!")
            break

        if not user_query:
            continue

        try:
            answer = ask_smart_librarian(user_query)
            print(f"\nAsistent:\n{answer}\n")
        except Exception as exc:
            print(f"\nEroare: {exc}\n")


if __name__ == "__main__":
    main()
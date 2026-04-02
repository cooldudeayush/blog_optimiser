import json
from urllib import error, request


OLLAMA_URL = "http://localhost:11434/api/generate"
OLLAMA_MODEL = "tinyllama"
OLLAMA_EMBED_URL = "http://localhost:11434/api/embed"
OLLAMA_EMBED_MODEL = "nomic-embed-text"


def generate_text(prompt: str) -> str:
    payload = json.dumps(
        {
            "model": OLLAMA_MODEL,
            "prompt": prompt,
            "stream": False,
        }
    ).encode("utf-8")

    http_request = request.Request(
        OLLAMA_URL,
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST",
    )

    try:
        with request.urlopen(http_request, timeout=120) as response:
            body = json.loads(response.read().decode("utf-8"))
    except error.URLError as exc:
        raise RuntimeError("Could not reach Ollama at http://localhost:11434.") from exc
    except json.JSONDecodeError as exc:
        raise RuntimeError("Received an invalid response from Ollama.") from exc

    text = body.get("response", "").strip()
    if not text:
        raise RuntimeError("Ollama returned an empty response.")

    return text


def embed_texts(texts: list[str]) -> list[list[float]]:
    if not texts:
        return []

    payload = json.dumps(
        {
            "model": OLLAMA_EMBED_MODEL,
            "input": texts,
        }
    ).encode("utf-8")

    http_request = request.Request(
        OLLAMA_EMBED_URL,
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST",
    )

    try:
        with request.urlopen(http_request, timeout=120) as response:
            body = json.loads(response.read().decode("utf-8"))
    except error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="ignore")
        raise RuntimeError(f"Ollama embedding error: {detail or exc.reason}") from exc
    except error.URLError as exc:
        raise RuntimeError("Could not reach Ollama embed API at http://localhost:11434.") from exc
    except json.JSONDecodeError as exc:
        raise RuntimeError("Received an invalid embedding response from Ollama.") from exc

    embeddings = body.get("embeddings", [])
    if not embeddings:
        raise RuntimeError("Ollama returned empty embeddings.")

    return embeddings

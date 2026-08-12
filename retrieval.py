from __future__ import annotations

import argparse
import hashlib
import math
import pickle
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


BASE_DIR = Path(__file__).resolve().parent
KB_DIR = BASE_DIR / "kb"
CACHE_PATH = BASE_DIR / "retrieval_index.pkl"
CACHE_VERSION = 1

CHARS_PER_TOKEN = 3.5
MIN_CHUNK_CHARS = int(400 * CHARS_PER_TOKEN)
TARGET_CHUNK_CHARS = int(500 * CHARS_PER_TOKEN)
MAX_CHUNK_CHARS = int(600 * CHARS_PER_TOKEN)
OVERLAP_CHARS = int(50 * CHARS_PER_TOKEN)

KB_ID_PATTERN = re.compile(r"^id:\s*(kb-\d{3})\s*$", re.MULTILINE)


@dataclass(frozen=True)
class Chunk:
    id: str
    kb_id: str
    text: str
    score: float


@dataclass(frozen=True)
class _Index:
    fingerprint: str
    chunks: tuple[Chunk, ...]
    vectorizer: TfidfVectorizer
    matrix: Any


_memory_index: _Index | None = None


def _kb_files() -> list[Path]:
    if not KB_DIR.is_dir():
        raise FileNotFoundError(f"Knowledge-base directory does not exist: {KB_DIR}")

    files = sorted(KB_DIR.glob("*.md"))
    if not files:
        raise FileNotFoundError(f"No Markdown files found in: {KB_DIR}")
    return files


def _fingerprint(files: list[Path]) -> str:
    digest = hashlib.sha256()
    for path in files:
        digest.update(path.name.encode("utf-8"))
        digest.update(b"\0")
        digest.update(path.read_bytes())
        digest.update(b"\0")
    return digest.hexdigest()


def _nearest_boundary(text: str, position: int, lower: int, upper: int) -> int:
    lower = max(0, lower)
    upper = min(len(text), upper)
    position = min(max(position, lower), upper)

    candidates: list[int] = []
    for match in re.finditer(r"\n\n|\n|(?<=[.!?])\s+|\s+", text[lower:upper]):
        candidates.append(lower + match.end())

    if not candidates:
        return position
    return min(candidates, key=lambda candidate: abs(candidate - position))


def _split_text(text: str) -> list[str]:
    text = text.strip()
    if not text:
        return []
    if len(text) <= MAX_CHUNK_CHARS:
        return [text]

    minimum_count = math.ceil(
        (len(text) - OVERLAP_CHARS) / (MAX_CHUNK_CHARS - OVERLAP_CHARS)
    )
    maximum_count = math.floor(
        (len(text) - OVERLAP_CHARS) / (MIN_CHUNK_CHARS - OVERLAP_CHARS)
    )

    if minimum_count > maximum_count:
        return [text]

    target_count = round(
        (len(text) - OVERLAP_CHARS) / (TARGET_CHUNK_CHARS - OVERLAP_CHARS)
    )
    chunk_count = min(max(target_count, minimum_count), maximum_count)
    step = (len(text) - OVERLAP_CHARS) / chunk_count
    boundary_radius = 80

    chunks: list[str] = []
    for number in range(chunk_count):
        if number == 0:
            start = 0
        else:
            desired_start = round(number * step)
            start = _nearest_boundary(
                text,
                desired_start,
                desired_start - boundary_radius,
                desired_start + boundary_radius,
            )

        if number == chunk_count - 1:
            end = len(text)
        else:
            desired_end = round((number + 1) * step + OVERLAP_CHARS)
            end = _nearest_boundary(
                text,
                desired_end,
                desired_end - boundary_radius,
                desired_end + boundary_radius,
            )

        chunk = text[start:end].strip()
        if chunk:
            chunks.append(chunk)

    return chunks


def _load_chunks(files: list[Path]) -> list[Chunk]:
    chunks: list[Chunk] = []

    for path in files:
        text = path.read_text(encoding="utf-8")
        match = KB_ID_PATTERN.search(text)
        if match is None:
            raise ValueError(f"Missing or invalid frontmatter id in {path.name}")

        kb_id = match.group(1)
        for number, chunk_text in enumerate(_split_text(text), start=1):
            chunks.append(
                Chunk(
                    id=f"{kb_id}#{number}",
                    kb_id=kb_id,
                    text=chunk_text,
                    score=0.0,
                )
            )

    if not chunks:
        raise ValueError("The knowledge base did not produce any chunks")
    return chunks


def _index_from_payload(payload: Any, fingerprint: str) -> _Index | None:
    if not isinstance(payload, dict):
        return None
    if payload.get("version") != CACHE_VERSION:
        return None
    if payload.get("fingerprint") != fingerprint:
        return None

    records = payload.get("chunks")
    vectorizer = payload.get("vectorizer")
    matrix = payload.get("matrix")
    if not isinstance(records, list) or vectorizer is None or matrix is None:
        return None

    try:
        chunks = tuple(
            Chunk(id=record[0], kb_id=record[1], text=record[2], score=0.0)
            for record in records
        )
    except (IndexError, TypeError):
        return None

    return _Index(
        fingerprint=fingerprint,
        chunks=chunks,
        vectorizer=vectorizer,
        matrix=matrix,
    )


def _read_cache(fingerprint: str) -> _Index | None:
    if not CACHE_PATH.is_file():
        return None

    try:
        with CACHE_PATH.open("rb") as cache_file:
            payload = pickle.load(cache_file)
    except (EOFError, OSError, pickle.PickleError, AttributeError, ImportError):
        return None

    return _index_from_payload(payload, fingerprint)


def _build_index(files: list[Path], fingerprint: str) -> _Index:
    chunks = _load_chunks(files)
    vectorizer = TfidfVectorizer()
    matrix = vectorizer.fit_transform(chunk.text for chunk in chunks)

    payload = {
        "version": CACHE_VERSION,
        "fingerprint": fingerprint,
        "chunks": [(chunk.id, chunk.kb_id, chunk.text) for chunk in chunks],
        "vectorizer": vectorizer,
        "matrix": matrix,
    }

    temporary_path = CACHE_PATH.with_suffix(CACHE_PATH.suffix + ".tmp")
    with temporary_path.open("wb") as cache_file:
        pickle.dump(payload, cache_file, protocol=pickle.HIGHEST_PROTOCOL)
    temporary_path.replace(CACHE_PATH)

    return _Index(
        fingerprint=fingerprint,
        chunks=tuple(chunks),
        vectorizer=vectorizer,
        matrix=matrix,
    )


def _get_index() -> _Index:
    global _memory_index

    files = _kb_files()
    fingerprint = _fingerprint(files)

    if _memory_index is not None and _memory_index.fingerprint == fingerprint:
        return _memory_index

    index = _read_cache(fingerprint)
    if index is None:
        index = _build_index(files, fingerprint)

    _memory_index = index
    return index


def retrieve(query: str, k: int) -> list[Chunk]:
    if not isinstance(query, str) or not query.strip():
        raise ValueError("query must be a non-empty string")
    if isinstance(k, bool) or not isinstance(k, int) or k <= 0:
        raise ValueError("k must be a positive integer")

    index = _get_index()
    query_vector = index.vectorizer.transform([query])
    scores = cosine_similarity(query_vector, index.matrix).ravel()
    ranked_indexes = sorted(
        range(len(index.chunks)),
        key=lambda position: (-float(scores[position]), position),
    )

    results: list[Chunk] = []
    for position in ranked_indexes[: min(k, len(ranked_indexes))]:
        source = index.chunks[position]
        results.append(
            Chunk(
                id=source.id,
                kb_id=source.kb_id,
                text=source.text,
                score=float(scores[position]),
            )
        )
    return results


def _positive_int(value: str) -> int:
    parsed = int(value)
    if parsed <= 0:
        raise argparse.ArgumentTypeError("k must be a positive integer")
    return parsed


def _main() -> None:
    parser = argparse.ArgumentParser(
        description="Retrieve relevant Acme Timesheets knowledge-base chunks."
    )
    parser.add_argument("query", help="Search query")
    parser.add_argument("k", type=_positive_int, help="Number of chunks to return")
    args = parser.parse_args()

    for chunk in retrieve(args.query, args.k):
        print(f"{chunk.id}  score={chunk.score:.6f}")
        print(chunk.text)
        print("-" * 80)


if __name__ == "__main__":
    _main()

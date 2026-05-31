from __future__ import annotations

import re
from collections import Counter
from pathlib import Path

STOPWORDS = {
    "a", "an", "and", "are", "as", "at", "be", "by", "for", "from", "in", "is",
    "it", "of", "on", "or", "that", "the", "this", "to", "with", "you", "your",
}


def clean_text(text: str) -> str:
    """Normalize whitespace and tame repeated punctuation."""
    text = re.sub(r"\s+", " ", text.strip())
    text = re.sub(r"([!?.,])\1{1,}", r"\1", text)
    text = re.sub(r"\s+([!?.,])", r"\1", text)
    return text


def enhance_prompt(idea: str) -> str:
    """Convert a rough idea into a structured execution prompt."""
    idea = clean_text(idea)
    return f"""You are an expert strategist, product designer, and senior engineer.

Goal: {idea}

Requirements:
- Ask only for missing critical information.
- Prefer practical, production-ready output.
- Include concise reasoning for trade-offs.
- Make the answer immediately executable.

Deliverables:
1. Clear implementation plan
2. Step-by-step execution
3. Code, copy, or commands when useful
4. Edge cases and verification steps
5. Suggested next improvements
""".strip()


def _sentences(text: str) -> list[str]:
    parts = re.split(r"(?<=[.!?])\s+", clean_text(text))
    return [p.strip() for p in parts if p.strip()]


def summarize_text(text: str, max_sentences: int = 3) -> str:
    """Simple frequency-based extractive summarizer."""
    sentences = _sentences(text)
    if len(sentences) <= max_sentences:
        return " ".join(sentences)

    words = re.findall(r"[a-zA-Z0-9']+", text.lower())
    freq = Counter(w for w in words if w not in STOPWORDS and len(w) > 2)

    scored = []
    for idx, sentence in enumerate(sentences):
        tokens = re.findall(r"[a-zA-Z0-9']+", sentence.lower())
        score = sum(freq.get(t, 0) for t in tokens) / max(len(tokens), 1)
        scored.append((score, idx, sentence))

    top = sorted(scored, reverse=True)[:max_sentences]
    ordered = sorted(top, key=lambda item: item[1])
    return " ".join(sentence for _, _, sentence in ordered)


def summarize_file(path: str | Path, max_sentences: int = 3) -> str:
    return summarize_text(Path(path).read_text(encoding="utf-8"), max_sentences=max_sentences)


def generate_readme(project_name: str, description: str) -> str:
    """Generate a polished starter README."""
    slug = re.sub(r"[^a-z0-9]+", "-", project_name.lower()).strip("-")
    return f"""# {project_name}

{description}

## Features

- Clean project structure
- Simple setup
- Developer-friendly documentation
- Ready for GitHub showcase

## Quick Start

```bash
git clone https://github.com/your-username/{slug}.git
cd {slug}
python -m venv .venv
source .venv/bin/activate
python -m pip install -e .
```

## Usage

```bash
# Add your usage examples here
```

## Roadmap

- [ ] Add core features
- [ ] Add tests
- [ ] Add CI/CD
- [ ] Publish first release

## License

MIT
""".strip() + "\n"

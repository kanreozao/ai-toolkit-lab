from __future__ import annotations

import argparse
from pathlib import Path

from .tools import clean_text, enhance_prompt, generate_readme, summarize_file, summarize_text


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="ai-tools",
        description="AI Toolkit Lab: prompt enhancer, summarizer, cleaner, and README generator.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_prompt = sub.add_parser("prompt", help="Enhance a rough idea into a structured AI prompt")
    p_prompt.add_argument("idea", nargs="+", help="Rough idea to enhance")

    p_clean = sub.add_parser("clean", help="Clean messy text")
    p_clean.add_argument("text", nargs="+", help="Text to clean")

    p_sum = sub.add_parser("summarize", help="Summarize text or a file path")
    p_sum.add_argument("input", help="Raw text or path to .txt/.md file")
    p_sum.add_argument("--sentences", type=int, default=3, help="Max summary sentences")

    p_readme = sub.add_parser("readme", help="Generate a starter README")
    p_readme.add_argument("project_name")
    p_readme.add_argument("description", nargs="+")

    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)

    if args.command == "prompt":
        print(enhance_prompt(" ".join(args.idea)))
    elif args.command == "clean":
        print(clean_text(" ".join(args.text)))
    elif args.command == "summarize":
        candidate = Path(args.input)
        if candidate.exists():
            print(summarize_file(candidate, max_sentences=args.sentences))
        else:
            print(summarize_text(args.input, max_sentences=args.sentences))
    elif args.command == "readme":
        print(generate_readme(args.project_name, " ".join(args.description)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

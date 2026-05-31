# AI Toolkit Lab

<p align="center">
  <b>Small, fast, zero-dependency AI productivity tools for builders.</b><br>
  Prompt enhancer · Summarizer · Text cleaner · README generator
</p>

<p align="center">
  <img alt="Python" src="https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white">
  <img alt="License" src="https://img.shields.io/badge/License-MIT-green?style=for-the-badge">
  <img alt="Status" src="https://img.shields.io/badge/Status-Active-success?style=for-the-badge">
</p>

---

## ✨ Features

- **Prompt Enhancer** — turns rough ideas into clean AI prompts.
- **Smart Summarizer** — extracts the highest-signal sentences from long text.
- **Text Cleaner** — removes extra spaces, repeated punctuation, and messy formatting.
- **README Generator** — creates a clean project README from a project name + description.
- **Zero dependency** — runs with standard Python only.

## 🚀 Quick Start

```bash
git clone https://github.com/your-username/ai-toolkit-lab.git
cd ai-toolkit-lab
python -m ai_toolkit.cli --help
```

Or run from source:

```bash
PYTHONPATH=src python -m ai_toolkit.cli prompt "build me a crypto portfolio tracker"
PYTHONPATH=src python -m ai_toolkit.cli clean "hello     world!!!"
PYTHONPATH=src python -m ai_toolkit.cli summarize docs/sample.txt
PYTHONPATH=src python -m ai_toolkit.cli readme "NeonBot" "Telegram automation bot for crypto farming"
```

## 🧪 Examples

### Prompt enhancer

```bash
PYTHONPATH=src python -m ai_toolkit.cli prompt "make landing page for ai bot"
```

Output:

```text
You are an expert product designer and full-stack engineer...
Goal: make landing page for ai bot
Deliverables:
- Clear implementation plan
- Production-ready code or copy
- Edge cases and verification steps
```

### README generator

```bash
PYTHONPATH=src python -m ai_toolkit.cli readme "Alpha Tools" "CLI tools for AI-powered automation"
```

## 📦 Project Structure

```text
ai-toolkit-lab/
├── src/ai_toolkit/
│   ├── cli.py
│   └── tools.py
├── tests/
├── docs/
├── .github/workflows/ci.yml
├── pyproject.toml
└── README.md
```

## 🛠️ Roadmap

- [ ] Web UI with FastAPI or Streamlit
- [ ] OpenAI / OpenRouter integration
- [ ] Export output to Markdown / JSON
- [ ] Prompt template library
- [ ] Chrome extension version

## 🤝 Contributing

Pull requests are welcome. For major changes, open an issue first to discuss what you want to improve.

## 📄 License

MIT — free to use, modify, and ship.

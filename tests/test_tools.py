from ai_toolkit.tools import clean_text, enhance_prompt, generate_readme, summarize_text


def test_clean_text_normalizes_noise():
    assert clean_text(" hello     world!!!  ") == "hello world!"


def test_enhance_prompt_contains_goal():
    prompt = enhance_prompt("build ai dashboard")
    assert "Goal: build ai dashboard" in prompt
    assert "Deliverables" in prompt


def test_summarize_text_limits_sentences():
    text = "AI tools help builders. Builders need speed. Speed improves shipping. Docs improve adoption."
    summary = summarize_text(text, max_sentences=2)
    assert summary.count(".") <= 2


def test_generate_readme_has_project_name():
    readme = generate_readme("Neon AI", "Tools for AI automation")
    assert "# Neon AI" in readme
    assert "Tools for AI automation" in readme

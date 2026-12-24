"""Rule: only app/ai_gateway may import AI SDKs. Fails on any import elsewhere, at any depth."""

import ast
from pathlib import Path

APP = Path(__file__).resolve().parents[1] / "app"
GATEWAY = APP / "ai_gateway"
AI_SDKS = {
    "openai",
    "anthropic",
    "google.genai",
    "vertexai",
    "google.cloud.aiplatform",
    "google.cloud.documentai",
}


def imported_modules(source: str) -> set[str]:
    modules: set[str] = set()
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Import):
            modules.update(alias.name for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module and node.level == 0:
            modules.add(node.module)
            modules.update(f"{node.module}.{alias.name}" for alias in node.names)
    return modules


def is_ai_sdk(module: str) -> bool:
    return any(module == sdk or module.startswith(sdk + ".") for sdk in AI_SDKS)


def violations(root: Path, allowed: Path) -> list[str]:
    found = []
    for path in sorted(root.rglob("*.py")):
        if allowed in path.parents:
            continue
        for module in sorted(imported_modules(path.read_text(encoding="utf-8"))):
            if is_ai_sdk(module):
                found.append(f"{path.relative_to(root)} imports {module}")
    return found


def test_only_the_gateway_imports_ai_sdks() -> None:
    assert violations(APP, GATEWAY) == []


def test_the_check_catches_a_violation(tmp_path: Path) -> None:
    (tmp_path / "ai_gateway").mkdir()
    (tmp_path / "ai_gateway" / "ok.py").write_text("import anthropic\n")
    (tmp_path / "api.py").write_text("def f():\n    from google import genai\n")
    assert violations(tmp_path, tmp_path / "ai_gateway") == ["api.py imports google.genai"]

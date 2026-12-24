"""Provider calls live here. The SDK import is local so the example runs without it installed."""


def summarize(text: str) -> str:
    try:
        import openai  # type: ignore[import-not-found]  # allowed: this is the gateway
    except ImportError:
        return text[:200]
    client = openai.OpenAI()
    response = client.responses.create(model="gpt-5-mini", input=f"Summarize:\n{text}")
    return str(response.output_text)

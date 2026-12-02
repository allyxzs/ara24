from ara24.config import settings

def generate_draft(goal: str, platform: str, tone: str) -> dict:
    """Safe deterministic fallback. Plug in an LLM provider after policy review."""
    if settings.llm_provider == "disabled" or not settings.openai_api_key:
        text = f"{goal.strip()}\n\nConteúdo de exemplo para {platform}. Revise antes de publicar."
        return {"text": text, "provider": "template", "requires_review": True}
    # LLM integration is a provider seam; no content is published from this route.
    return {"text": f"{goal.strip()}\n\nRascunho gerado para {platform} ({tone}). Revise antes de publicar.", "provider": "placeholder", "requires_review": True}

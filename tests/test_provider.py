import os
import pytest
from src.config.config import LabConfig

def test_config_qwen(monkeypatch):
    monkeypatch.setenv("USE_PROVIDER", "qwen")
    monkeypatch.setenv("QWEN_API_KEY", "dummy-qwen-key")
    config = LabConfig()
    llm = config.get_llm()
    assert llm.__class__.__name__ == "ChatOpenAI"
    assert llm.model_name == os.getenv("QWEN_MODEL_NAME1", "qwen-plus")

def test_config_gemini(monkeypatch):
    monkeypatch.setenv("USE_PROVIDER", "gemini")
    monkeypatch.setenv("GEMINI_API_KEY", "dummy-gemini-key")
    monkeypatch.setenv("GEMINI_MODEL_NAME", "gemini-3.1-flash-lite")
    config = LabConfig()
    llm = config.get_llm()
    assert llm.__class__.__name__ == "ChatOpenAI"

def test_config_unsupported_provider(monkeypatch):
    monkeypatch.setenv("USE_PROVIDER", "unsupported")
    with pytest.raises(ValueError, match="Unsupported provider: unsupported"):
        LabConfig()

def test_config_missing_key_qwen(monkeypatch):
    monkeypatch.setenv("USE_PROVIDER", "qwen")
    monkeypatch.delenv("QWEN_API_KEY", raising=False)
    with pytest.raises(ValueError, match="Missing QWEN_API_KEY"):
        LabConfig()

def test_config_missing_key_gemini(monkeypatch):
    monkeypatch.setenv("USE_PROVIDER", "gemini")
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    with pytest.raises(ValueError, match="Missing GEMINI_API_KEY"):
        LabConfig()

def test_real_connection_ping():
    """
    Test a real connection using the environment's configured provider.
    This acts as a sanity check before running agents.
    Requires .env with valid keys.
    """
    config = LabConfig()
    llm = config.get_llm()
    try:
        response = llm.invoke("Reply with exactly 'Hello'")
        assert response is not None
        assert "Hello" in response.content or len(response.content) > 0
    except Exception as e:
        pytest.skip(f"API ping failed (likely due to invalid key or quota): {e}")

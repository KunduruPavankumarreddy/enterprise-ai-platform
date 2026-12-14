from app.config.settings import settings


def test_settings_defaults():
    assert settings.LLM_PROVIDER == "ollama"
    assert settings.LLM_MODEL
    assert isinstance(settings.TEMPERATURE, float)
    assert settings.MAX_RETRIES > 0
    assert settings.REQUEST_TIMEOUT > 0
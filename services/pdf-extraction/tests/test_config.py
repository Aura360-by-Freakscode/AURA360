import pytest
from pydantic import ValidationError


def test_gemini_key_requires_explicit_configuration(monkeypatch, tmp_path):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("PDF_EXTRACTION_GEMINI_API_KEY", "test-only")
    from app.config import Settings

    assert Settings().gemini_api_key == "test-only"

    monkeypatch.delenv("PDF_EXTRACTION_GEMINI_API_KEY")
    with pytest.raises(ValidationError, match="gemini_api_key"):
        Settings()

    monkeypatch.setenv("PDF_EXTRACTION_GEMINI_API_KEY", "   ")
    with pytest.raises(ValidationError, match="gemini_api_key"):
        Settings()

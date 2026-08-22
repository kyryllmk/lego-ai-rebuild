import pytest

import lego_ai_rebuild
from lego_ai_rebuild.config import AppConfig, ConfigurationError


def test_package_imports() -> None:
    assert lego_ai_rebuild.__version__ == "0.1.0"


def test_missing_api_key_does_not_break_default_config(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.delenv("REBRICKABLE_API_KEY", raising=False)

    config = AppConfig.from_env()

    assert config.rebrickable_api_key is None


def test_required_api_key_has_clear_error(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("REBRICKABLE_API_KEY", raising=False)

    with pytest.raises(ConfigurationError, match="REBRICKABLE_API_KEY is required"):
        AppConfig.from_env(require_rebrickable_api_key=True)

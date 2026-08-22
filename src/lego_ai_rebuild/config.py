"""Configuration helpers for local development and future API access."""

import os
from dataclasses import dataclass

from dotenv import load_dotenv

REBRICKABLE_API_KEY_ENV = "REBRICKABLE_API_KEY"


class ConfigurationError(RuntimeError):
    """Raised when required configuration is missing."""


@dataclass(frozen=True)
class AppConfig:
    """Runtime configuration loaded from environment variables."""

    rebrickable_api_key: str | None = None

    @classmethod
    def from_env(cls, *, require_rebrickable_api_key: bool = False) -> "AppConfig":
        """Load configuration without making package imports depend on secrets."""
        load_dotenv()
        api_key = os.getenv(REBRICKABLE_API_KEY_ENV)

        if require_rebrickable_api_key and not api_key:
            raise ConfigurationError(
                f"{REBRICKABLE_API_KEY_ENV} is required for Rebrickable API access. "
                "Create a local .env from .env.example or set the variable in your "
                "shell environment."
            )

        return cls(rebrickable_api_key=api_key)

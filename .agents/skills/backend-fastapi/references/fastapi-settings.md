---
name: fastapi-settings
description: Implement typed application configuration using Pydantic Settings. Use when creating or modifying FastAPI settings, environment variables, secret validation, or application configuration.
---

## Guidelines

- Centralize application configuration in `src/<package_name>/config.py`.
- Use Pydantic V2 and `pydantic-settings` for typed configuration.
- Use uppercase field names matching environment variables.
- Use `Literal` for configuration values with predefined options.
- Use `SecretStr` for credentials, tokens, and application secrets.
- Use `Annotated` and reusable validators for custom validation.
- Provide sensible defaults for non-sensitive configuration.
- Require secrets explicitly without hardcoded defaults.
- Instantiate settings once and reuse the instance throughout the application.
- Fail fast when required configuration is missing or invalid.
- Disable debug mode by default.
- Maintain `.env.example` with non-sensitive example values.
- Never commit `.env` or expose raw secrets in logs.
- Never access environment variables directly outside the configuration module.

## Patterns

### Application Settings

Use the following implementation as the baseline.
Extend settings according to application requirements.

```python
import re
from typing import Annotated, Literal

from pydantic import AfterValidator, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

APP_KEY_PATTERN = re.compile(r"^[A-Za-z0-9_-]{32,}$")


def validate_app_key(secret: SecretStr) -> SecretStr:
    raw = secret.get_secret_value()

    if not APP_KEY_PATTERN.fullmatch(raw):
        raise ValueError(
            "APP_KEY must be at least 32 URL-safe characters "
            "([A-Za-z0-9_-])."
        )

    return secret


SecretAppKey = Annotated[
    SecretStr,
    AfterValidator(validate_app_key),
]


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
        case_sensitive=True,
        env_ignore_empty=True,
    )

    # Application
    APP_NAME: str = "FastAPI"
    APP_VERSION: str = "0.1.0"
    APP_ENV: Literal["local", "staging", "production"] = "local"
    APP_DEBUG: bool = False
    APP_KEY: SecretAppKey


settings = Settings()
```

### Configuration Usage

Import the shared settings instance instead of creating
additional instances throughout the application.

```python
from my_app.config import settings

app_name = settings.APP_NAME
```

Access raw secret values only when required by the consuming
operation.

```python
key = settings.APP_KEY.get_secret_value()
```

### Environment File

Maintain `.env.example` alongside `pyproject.toml`.

```dotenv
APP_NAME=FastAPI
APP_VERSION=0.1.0
APP_ENV=local
APP_DEBUG=true
APP_KEY=
```

Generate APP_KEY with a cryptographically secure random generator and write
it directly to the project's secret manager or a private, ignored local
environment file. Preserve existing keys unless rotation is requested.
Never print or return secrets in tool output, logs or conversation.
Report only whether the key is present and valid.

## Verification

- Verify that missing required secrets raise validation errors.
- Verify that malformed application keys are rejected.
- Verify that unsupported environment values are rejected.
- Verify that environment variables override default values.
- Verify that secret values are not exposed in logs or responses.
- Verify that production deployments disable debug mode.
- Verify that `.env` is excluded from version control.
- Verify that `.env.example` reflects supported configuration fields.

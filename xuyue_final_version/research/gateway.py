"""Load local model credentials into the pipeline's server-side clients."""

import os
from urllib.parse import urlsplit

from agent1.llm import ChatClient

from .common import PROJECT_ROOT

USER_AGENT = "factor-research-connectivity-check/1.0"
ANTHROPIC_NAMES = ("ANTHROPIC_BASE_URL", "ANTHROPIC_AUTH_TOKEN", "ANTHROPIC_MODEL")


def local_environment():
    path = PROJECT_ROOT / ".env"
    values = {}
    if path.is_file():
        for line in path.read_text(encoding="utf-8-sig").splitlines():
            name, separator, value = line.strip().removeprefix("export ").partition("=")
            if separator and name.strip().isidentifier():
                values[name.strip()] = value.strip().strip("\"'")
    return {**values, **os.environ}


def build_client(stage, settings, environment, *, emit=None):
    settings = dict(settings)
    names = tuple(settings.get(key, f"AGENT{stage}_{suffix}") for key, suffix in
                  zip(("base_url_env", "api_key_env", "model_env"), ("BASE_URL", "API_KEY", "MODEL")))
    if all(environment.get(name) for name in names):
        return ChatClient(dict(settings, base_url_env=names[0], api_key_env=names[1], model_env=names[2]),
                          environment=environment, emit=emit)
    if any(environment.get(name) for name in names):
        raise ValueError(f"Agent {stage} model configuration is incomplete")
    if not all(environment.get(name) for name in ANTHROPIC_NAMES):
        raise ValueError(f"Agent {stage} LLM mode needs the model URL, credential and model ID in the local .env or environment")
    base = environment[ANTHROPIC_NAMES[0]].rstrip("/")
    if not urlsplit(base).path.endswith("/v1"):
        base += "/v1"
    settings.update(base_url_env=ANTHROPIC_NAMES[0], api_key_env=ANTHROPIC_NAMES[1], model_env=ANTHROPIC_NAMES[2],
                    auth_header="Authorization", user_agent=USER_AGENT)
    return ChatClient(settings, environment={**environment, ANTHROPIC_NAMES[0]: base}, emit=emit, native_messages=True)

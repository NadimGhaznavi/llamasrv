"""llama.cpp configuration keys, defaults and command-line contract."""

from typing import Final


class DLlama:
    SECTION: Final[str] = "llama"
    BINARY: Final[str] = "binary"
    MODEL_DIR: Final[str] = "model_dir"
    MODEL: Final[str] = "model"
    MMPROJ: Final[str] = "mmproj"
    CONTEXT_SIZE: Final[str] = "context_size"
    REASONING: Final[str] = "reasoning"
    REASONING_BUDGET: Final[str] = "reasoning_budget"
    METRICS: Final[str] = "metrics"
    JINJA: Final[str] = "jinja"
    DEFAULT_BINARY: Final[str] = "/opt/prod/llama.cpp/bin/llama-server"
    DEFAULT_MODEL_DIR: Final[str] = "/opt/prod/models"
    DEFAULT_METRICS: Final[bool] = True
    DEFAULT_JINJA: Final[bool] = True
    DEFAULT_REASONING: Final[bool] = True
    DEFAULT_REASONING_BUDGET: Final[int] = 1536
    MIN_REASONING_BUDGET: Final[int] = -1
    DEFAULT_IMAGE_MIN_TOKENS: Final[int] = 1024
    MODEL_OPTION: Final[str] = "--model"
    MMPROJ_OPTION: Final[str] = "--mmproj"
    IMAGE_MIN_TOKENS_OPTION: Final[str] = "--image-min-tokens"
    CONTEXT_OPTION: Final[str] = "-c"
    HOST_OPTION: Final[str] = "--host"
    PORT_OPTION: Final[str] = "--port"
    METRICS_OPTION: Final[str] = "--metrics"
    JINJA_OPTION: Final[str] = "--jinja"
    NO_JINJA_OPTION: Final[str] = "--no-jinja"
    REASONING_OPTION: Final[str] = "--reasoning"
    REASONING_ON: Final[str] = "on"
    REASONING_OFF: Final[str] = "off"
    REASONING_BUDGET_OPTION: Final[str] = "--reasoning-budget"
    HEALTH_TIMEOUT: Final[float] = 2.0
    HEALTH_RESPONSE_LIMIT: Final[int] = 65536

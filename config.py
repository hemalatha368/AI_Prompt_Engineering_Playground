import os


class Config:
    DEBUG = True
    SECRET_KEY = os.environ.get(
        "SECRET_KEY",
        "ai-prompt-playground-secret-key"
    )

    PROJECT_NAME = "AI Prompt Engineering Playground"

    SUPPORTED_TECHNIQUES = [
        "zero_shot",
        "few_shot",
        "self_consistency",
        "tree_of_thought",
        "react"
    ]
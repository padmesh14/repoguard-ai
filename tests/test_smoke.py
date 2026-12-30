
from repoguard.core.config import settings


def test_application_name():
    assert settings.app_name == "RepoGuard AI"


def test_base_model_configuration():
    assert settings.model_id == (
        "Qwen/Qwen2.5-Coder-1.5B-Instruct"
    )

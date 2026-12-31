"""Configure test isolation for Townlight Grants tests."""

import os
import tempfile
from pathlib import Path

import pytest

os.environ.pop("TOWNLIGHT_PROFILE_ROOT", None)
os.environ.pop("CIVICGRANTS_GRANT_DB_URL", None)
os.environ.pop("CIVICGRANTS_STAFF_API_KEY", None)
os.environ.pop("CIVICGRANTS_PUBLIC_AGENTS_ENABLED", None)
os.environ.pop("CIVICGRANTS_AI_TRAINING_ALLOWED", None)
os.environ.pop("CIVICGRANTS_DELEGATED_AGENTS_ENABLED", None)
os.environ.pop("CIVICGRANTS_AGENT_RATE_LIMIT_PER_MINUTE", None)
os.environ["CIVICGRANTS_AGENT_ACCESS_PATH"] = str(
    Path(tempfile.gettempdir())
    / "townlight-agent-access"
    / f"civicgrants-test-{os.getpid()}.json"
)
os.environ["CIVICGRANTS_TESTING"] = "1"

import townlight_grants.main as main_module


@pytest.fixture(autouse=True)
def _reset_public_rate_limiter():
    limiter = getattr(main_module.app.state, "public_rate_limiter", None)
    if limiter is not None:
        limiter.reset()
    yield

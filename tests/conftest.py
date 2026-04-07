import pytest
import copy
from fastapi.testclient import TestClient
from src.app import app, activities


@pytest.fixture
def client():
    """Test client for FastAPI app"""
    return TestClient(app)


@pytest.fixture(autouse=True)
def reset_activities():
    """Reset activities database before each test"""
    original = copy.deepcopy(activities)
    yield
    activities.clear()
    activities.update(original)


@pytest.fixture
def sample_email():
    """Sample email for testing"""
    return "test@mergington.edu"


@pytest.fixture
def existing_activity():
    """Name of an existing activity for testing"""
    return "Chess Club"


@pytest.fixture
def non_existing_activity():
    """Name of a non-existing activity for testing"""
    return "NonExistent Activity"
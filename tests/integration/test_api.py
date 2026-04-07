import pytest
from src.app import activities


def test_root_redirect(client):
    """Test root endpoint redirects to static index"""
    # Arrange - nothing special

    # Act
    response = client.get("/")

    # Assert
    assert response.status_code == 200  # RedirectResponse, but TestClient follows redirects by default?
    # Actually, RedirectResponse returns 307, but TestClient might follow.
    # Let's check: FastAPI RedirectResponse is 307, but for static, it might be different.
    # The root returns RedirectResponse(url="/static/index.html"), so status 307
    # But TestClient follows redirects, so it should get 200 from the static file.
    # To test redirect, use follow_redirects=False
    response = client.get("/", follow_redirects=False)
    assert response.status_code == 307
    assert "/static/index.html" in response.headers["location"]


def test_get_activities(client):
    """Test getting all activities"""
    # Arrange - nothing special

    # Act
    response = client.get("/activities")

    # Assert
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, dict)
    assert len(data) == 9  # Number of activities
    assert "Chess Club" in data
    assert "participants" in data["Chess Club"]
    assert isinstance(data["Chess Club"]["participants"], list)


def test_signup_successful(client, sample_email):
    """Test successful signup via API"""
    # Arrange
    activity_name = "Programming Class"

    # Act
    response = client.post(f"/activities/{activity_name}/signup",
                          params={"email": sample_email})

    # Assert
    assert response.status_code == 200
    data = response.json()
    assert "Signed up" in data["message"]
    assert sample_email in data["message"]
    assert activity_name in data["message"]
    assert sample_email in activities[activity_name]["participants"]


def test_signup_activity_not_found(client, sample_email):
    """Test signup for non-existent activity via API"""
    # Arrange
    activity_name = "NonExistent Activity"

    # Act
    response = client.post(f"/activities/{activity_name}/signup",
                          params={"email": sample_email})

    # Assert
    assert response.status_code == 404
    data = response.json()
    assert "Activity not found" in data["detail"]


def test_signup_already_signed_up(client):
    """Test signup when already signed up via API"""
    # Arrange
    activity_name = "Chess Club"
    email = "michael@mergington.edu"  # Already signed up

    # Act
    response = client.post(f"/activities/{activity_name}/signup",
                          params={"email": email})

    # Assert
    assert response.status_code == 400
    data = response.json()
    assert "already signed up" in data["detail"]


def test_unregister_successful(client):
    """Test successful unregister via API"""
    # Arrange
    activity_name = "Chess Club"
    email = "michael@mergington.edu"  # Already signed up
    initial_count = len(activities[activity_name]["participants"])

    # Act
    response = client.delete(f"/activities/{activity_name}/signup",
                            params={"email": email})

    # Assert
    assert response.status_code == 200
    data = response.json()
    assert "Removed" in data["message"]
    assert email in data["message"]
    assert activity_name in data["message"]
    assert email not in activities[activity_name]["participants"]
    assert len(activities[activity_name]["participants"]) == initial_count - 1


def test_unregister_activity_not_found(client, sample_email):
    """Test unregister from non-existent activity via API"""
    # Arrange
    activity_name = "NonExistent Activity"

    # Act
    response = client.delete(f"/activities/{activity_name}/signup",
                            params={"email": sample_email})

    # Assert
    assert response.status_code == 404
    data = response.json()
    assert "Activity not found" in data["detail"]


def test_unregister_not_signed_up(client, sample_email):
    """Test unregister when not signed up via API"""
    # Arrange
    activity_name = "Chess Club"

    # Act
    response = client.delete(f"/activities/{activity_name}/signup",
                            params={"email": sample_email})

    # Assert
    assert response.status_code == 400
    data = response.json()
    assert "not signed up" in data["detail"]
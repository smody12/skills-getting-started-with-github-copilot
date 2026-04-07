import pytest
from fastapi import HTTPException
from src.app import signup_for_activity, unregister_from_activity, activities


def test_signup_successful():
    """Test successful signup for an activity"""
    # Arrange
    activity_name = "Chess Club"
    email = "new_student@mergington.edu"
    initial_participants = activities[activity_name]["participants"].copy()

    # Act
    result = signup_for_activity(activity_name, email)

    # Assert
    assert email in activities[activity_name]["participants"]
    assert len(activities[activity_name]["participants"]) == len(initial_participants) + 1
    assert result == {"message": f"Signed up {email} for {activity_name}"}


def test_signup_activity_not_found():
    """Test signup for non-existent activity"""
    # Arrange
    activity_name = "NonExistent Activity"
    email = "test@mergington.edu"

    # Act & Assert
    with pytest.raises(HTTPException) as exc_info:
        signup_for_activity(activity_name, email)

    assert exc_info.value.status_code == 404
    assert "Activity not found" in exc_info.value.detail


def test_signup_already_signed_up():
    """Test signup when student is already signed up"""
    # Arrange
    activity_name = "Chess Club"
    email = "michael@mergington.edu"  # Already in participants

    # Act & Assert
    with pytest.raises(HTTPException) as exc_info:
        signup_for_activity(activity_name, email)

    assert exc_info.value.status_code == 400
    assert "already signed up" in exc_info.value.detail


def test_unregister_successful():
    """Test successful unregistration from an activity"""
    # Arrange
    activity_name = "Chess Club"
    email = "michael@mergington.edu"  # Already signed up
    initial_participants = activities[activity_name]["participants"].copy()

    # Act
    result = unregister_from_activity(activity_name, email)

    # Assert
    assert email not in activities[activity_name]["participants"]
    assert len(activities[activity_name]["participants"]) == len(initial_participants) - 1
    assert result == {"message": f"Removed {email} from {activity_name}"}


def test_unregister_activity_not_found():
    """Test unregister from non-existent activity"""
    # Arrange
    activity_name = "NonExistent Activity"
    email = "test@mergington.edu"

    # Act & Assert
    with pytest.raises(HTTPException) as exc_info:
        unregister_from_activity(activity_name, email)

    assert exc_info.value.status_code == 404
    assert "Activity not found" in exc_info.value.detail


def test_unregister_not_signed_up():
    """Test unregister when student is not signed up"""
    # Arrange
    activity_name = "Chess Club"
    email = "not_signed_up@mergington.edu"

    # Act & Assert
    with pytest.raises(HTTPException) as exc_info:
        unregister_from_activity(activity_name, email)

    assert exc_info.value.status_code == 400
    assert "not signed up" in exc_info.value.detail
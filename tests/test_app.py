import pytest

def test_get_activities(client):
    """Test retrieving all activities."""
    response = client.get("/activities")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, dict)
    assert "Chess Club" in data
    assert "Programming Class" in data

@pytest.mark.parametrize("email", ["new1@mergington.edu", "new2@mergington.edu"])
def test_signup(client, email):
    """Test successful signup for an activity."""
    response = client.post("/activities/Chess Club/signup", params={"email": email})
    assert response.status_code == 200
    data = response.json()
    assert data["message"] == f"Signed up {email} for Chess Club"
    
    # Verify the email was added
    activities_response = client.get("/activities")
    activities_data = activities_response.json()
    assert email in activities_data["Chess Club"]["participants"]

def test_signup_already_signed_up(client):
    """Test signup failure when student is already signed up."""
    email = "new@mergington.edu"
    # First signup
    client.post("/activities/Chess Club/signup", params={"email": email})
    # Second signup
    response = client.post("/activities/Chess Club/signup", params={"email": email})
    assert response.status_code == 400
    data = response.json()
    assert data["detail"] == "Student already signed up for this activity"

def test_signup_activity_not_found(client):
    """Test signup failure for non-existent activity."""
    response = client.post("/activities/NonExistent Activity/signup", params={"email": "test@mergington.edu"})
    assert response.status_code == 404
    data = response.json()
    assert data["detail"] == "Activity not found"

def test_root_redirect(client):
    """Test root endpoint redirects to static index."""
    response = client.get("/")
    assert response.status_code == 307
    assert response.headers["location"] == "/static/index.html"

@pytest.mark.parametrize("email", ["michael@mergington.edu", "daniel@mergington.edu"])
def test_unregister(client, email):
    """Test successful unregistration from an activity."""
    response = client.delete("/activities/Chess Club/signup", params={"email": email})
    assert response.status_code == 200
    data = response.json()
    assert data["message"] == f"Unregistered {email} from Chess Club"
    
    # Verify the email was removed
    activities_response = client.get("/activities")
    activities_data = activities_response.json()
    assert email not in activities_data["Chess Club"]["participants"]

def test_unregister_not_signed_up(client):
    """Test unregistration failure when student is not signed up."""
    response = client.delete("/activities/Chess Club/signup", params={"email": "notsigned@mergington.edu"})
    assert response.status_code == 400
    data = response.json()
    assert data["detail"] == "Student not signed up for this activity"

def test_unregister_activity_not_found(client):
    """Test unregistration failure for non-existent activity."""
    response = client.delete("/activities/NonExistent Activity/signup", params={"email": "test@mergington.edu"})
    assert response.status_code == 404
    data = response.json()
    assert data["detail"] == "Activity not found"
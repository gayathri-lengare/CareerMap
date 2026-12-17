import pytest
import requests

BASE_URL = "http://127.0.0.1:5000"

def test_recommend_valid_input():
    payload = {
        "email": "test@example.com",
        "marks": 93,
        "branch": "CSE"
    }
    response = requests.post(f"{BASE_URL}/recommend", json=payload)
    data = response.json()

    assert response.status_code == 200
    assert "recommended_colleges" in data
    assert "PICT, Pune" in data["recommended_colleges"]

def test_recommend_missing_fields():
    payload = {
        "email": "test@example.com"
    }
    response = requests.post(f"{BASE_URL}/recommend", json=payload)
    data = response.json()

    assert response.status_code == 400
    assert "error" in data

def test_recommend_invalid_marks():
    payload = {
        "email": "test@example.com",
        "marks": "abc",
        "branch": "CSE"
    }
    response = requests.post(f"{BASE_URL}/recommend", json=payload)
    assert response.status_code == 400

@pytest.mark.parametrize("branch,marks,expected_college", [
    ("IT", 87, "VIT, Pune"),
    ("MECH", 82, "Walchand College of Engineering, Sangli"),
    ("CIVIL", 55, "SVERI's College of Engineering, Pandharpur"),
])
def test_recommend_multiple_branches(branch, marks, expected_college):
    payload = {
        "email": "param_test@example.com",
        "marks": marks,
        "branch": branch
    }
    response = requests.post(f"{BASE_URL}/recommend", json=payload)
    data = response.json()

    assert response.status_code == 200
    assert expected_college in data["recommended_colleges"]

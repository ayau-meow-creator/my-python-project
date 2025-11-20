import requests

def test_github_api_status():
    #GitHub API тексеру
    response = requests.get("https://api.github.com")
    assert response.status_code == 200

def test_github_api_json():
    #Жауап JSON форматында екенін тексеру
    response = requests.get("https://api.github.com")
    data = response.json()
    assert "current_user_url" in data


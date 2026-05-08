"""Auth API test examples for the DummyJSON demo service."""
from pprint import pprint
from src.clients.auth_client import AuthClient


def test_post_auth_login_happy_path() -> None:
    """Check that POST https://dummyjson.com/auth/login accepts demo credentials."""
    client = AuthClient()

    response = client.login(username="emilys", password="emilyspass")

    print('\n\n\nResponse:')
    pprint(response.json(), indent=4)

    assert response.status_code == 200

    body = response.json()
    assert body["username"] == "emilys"
    assert "accessToken" in body
    assert "refreshToken" in body

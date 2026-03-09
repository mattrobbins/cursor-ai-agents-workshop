from __future__ import annotations

from typing import Any

from src.clients.http_client import HttpClient


class AuthClient:
    def __init__(self) -> None:
        """Create the auth client with the shared HTTP wrapper."""
        self.http_client = HttpClient()

    def login(self, username: str, password: str, expires_in_mins: int = 30) -> Any:
        """Log in a user and return the raw API response."""
        return self.http_client.post(
            "/auth/login",
            json={
                "username": username,
                "password": password,
                "expiresInMins": expires_in_mins,
            },
        )

from __future__ import annotations

from typing import Any

import requests

from config.settings import settings


class HttpClient:
    def __init__(self) -> None:
        """Create a reusable HTTP client with the configured base URL."""
        self.base_url = settings.base_url.rstrip("/")
        self.session = requests.Session()
        self.session.headers.update({"Content-Type": "application/json"})

    def get(self, path: str, **kwargs: Any) -> requests.Response:
        """Send a GET request to the given API path."""
        return self.session.get(f"{self.base_url}{path}", timeout=10, **kwargs)

    def post(self, path: str, **kwargs: Any) -> requests.Response:
        """Send a POST request to the given API path."""
        return self.session.post(f"{self.base_url}{path}", timeout=10, **kwargs)

from __future__ import annotations

from typing import Any

from src.clients.http_client import HttpClient


class ProductClient:
    def __init__(self) -> None:
        """Create the product client with the shared HTTP wrapper."""
        self.http_client = HttpClient()

    def get_product_by_id(self, product_id: int) -> Any:
        """Fetch a single product by its API id."""
        return self.http_client.get(f"/products/{product_id}")

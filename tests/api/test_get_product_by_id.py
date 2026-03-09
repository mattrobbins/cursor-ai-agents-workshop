"""Product API test examples for the DummyJSON demo service."""
from pprint import pprint
from src.clients.product_client import ProductClient


def test_get_product_by_id_smoke() -> None:
    """Check that GET https://dummyjson.com/products/1 returns one product."""
    client = ProductClient()

    response = client.get_product_by_id(1)

    print('\n\n\nResponse:')
    pprint(response.json(), indent=4)

    assert response.status_code == 200

    body = response.json()
    assert body["id"] == 1
    assert "title" in body

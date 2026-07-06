from helpers import get_product_by_barcode
from unittest.mock import patch


@patch("helpers.requests.get")
def test_get_product(mock_get):

    mock_get.return_value.status_code = 200

    mock_get.return_value.json.return_value = {
        "status": 1,
        "product": {
            "product_name": "Milk",
            "brands": "Brookside",
            "ingredients_text": "Milk"
        }
    }

    result = get_product_by_barcode("123")

    assert result["product_name"] == "Milk"
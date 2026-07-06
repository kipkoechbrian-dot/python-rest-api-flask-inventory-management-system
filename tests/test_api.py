from app import app


def test_get_inventory():

    client = app.test_client()

    response = client.get("/inventory")

    assert response.status_code == 200


def test_add_inventory():

    client = app.test_client()

    response = client.post(
        "/inventory",
        json={
            "product_name": "Coffee",
            "brand": "Java",
            "price": 300,
            "stock": 10
        }
    )

    assert response.status_code == 201


def test_patch_inventory():

    client = app.test_client()

    response = client.patch(
        "/inventory/1",
        json={
            "price": 999
        }
    )

    assert response.status_code == 200


def test_delete_inventory():

    client = app.test_client()

    response = client.delete("/inventory/2")

    assert response.status_code == 200
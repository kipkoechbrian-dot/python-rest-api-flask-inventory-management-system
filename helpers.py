import requests

def get_product_by_barcode(barcode):

    url = f"https://world.openfoodfacts.org/api/v0/product/{barcode}.json"

    response = requests.get(url)

    if response.status_code == 200:

        data = response.json()

        if data["status"] == 1:
            return {
                "product_name": data["product"].get("product_name"),
                "brand": data["product"].get("brands"),
                "ingredients": data["product"].get("ingredients_text")
            }

    return None
import httpx


def test_get_pet_for_id():
    new_pet ={
      "category": {
        "id": 0,
        "name": "Cats"
      },
      "name": "Arnold",
      "photoUrls": [
        "string"
      ],
      "tags": [
        {
          "id": 0,
          "name": "musik"
        }
      ],
      "status": "available"
    }

    pet = httpx.post("https://petstore.swagger.io/v2/pet", json=new_pet)
    pet_id = pet.json()["id"]


    response = httpx.get(f"https://petstore.swagger.io/v2/pet/{pet_id}")
    pet_info = response.json()

    assert response.status_code == 200
    assert pet_info["id"] == pet_id


    httpx.delete(f"https://petstore.swagger.io/v2/pet/{pet_id}")

def test_find_pets_by_status():
    response = httpx.get("https://petstore.swagger.io/v2/pet/findByStatus", params={"status": "pending"})
    pets_info = response.json()

    assert response.status_code == 200
    for i in pets_info:
        assert i["status"] == "pending"


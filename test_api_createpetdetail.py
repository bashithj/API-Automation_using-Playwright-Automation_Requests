import requests
import pytest


base_url = "https://petstore.swagger.io/v2"
endpoint = "/pet"
id = {}


@pytest.fixture(scope="session")
def test_create_pet_detail():
    # pre-requisites before request -- BASE URL, Endpoint, Headers, Auth, request body /Payload
    # Action / sending request--  HTTP METHOD -- GET/POST/PUT/DELETE
    # Response validation / Post request / Post condition --  Response Payload, Status code, Headers, Cookies

    # Pre-requisites
    headers = {
        "content-type": "application/json"
    }

    request_body = {
  "id": 7777,
  "category": {
    "id": 7,
    "name": "chennaicat"
  },
  "name": "catchennai",
  "photoUrls": [
    "string"
  ],
  "tags": [
    {
      "id": 77,
      "name": "cat"
    }
  ],
  "status": "available"
}
    
    # Action
    response = requests.post(url=f"{base_url}{endpoint}",headers=headers,json=request_body)


    # Response Validation
    assert response.status_code == 200, f"Expected status code is 200, but we got {response.status_code}"
    response_payload = response.json()
    id = response_payload.get("id")
    assert id == 7777, f"Expected pet id is 7777, but we got {id}"
    name = response_payload.get("name")
    assert name == "catchennai", f"Expected pet name is 'catchennai', but we got {name}"
    tag_name = response_payload["tags"][0]["name"]
    assert tag_name == "cat", f"Expected tag name is 'cat', but we got {tag_name}"
    category_id = response_payload["category"]["id"]
    assert category_id == 7, f"Expected category id is 7, but we got {category_id}"
    category_name = response_payload["category"]["name"]
    assert category_name == "chennaicat", f"Expected category name is 'chennaicat', but we got {category_name}"
    status = response_payload["status"]
    assert status == "available", f"Expected status is 'available', but we got {status}"
    return id


def test_api_get_pet_detail(test_create_pet_detail):
    pet_id = test_create_pet_detail
    response = requests.get(url=f"{base_url}{endpoint}/{pet_id}")
    assert response.status_code == 200, f"Expected status code is 200, but we got {response.status_code}"
    response_payload = response.json()
    id = response_payload.get("id")
    assert id == pet_id, f"Expected pet id is {pet_id}, but we got {id}"




import requests
import pytest  
import os

from test_api_createpetdetail import test_create_pet_detail

base_url = "https://petstore.swagger.io/v2"
endpoint = "/pet"
query_params = {"status": "available"}
petID = 496777

def test_get_availabledata():
    response = requests.get(f"{base_url + endpoint}/findByStatus", params=query_params)
    status_code = response.status_code
    assert status_code == 200, f"Expected status code 200, but got {status_code}"
    json_response = response.json()
    assert "products" not in json_response, "'products' key found in the response"


def test_get_specific_pet_details():
    response = requests.get(f"{base_url}{endpoint}/{petID}")
    status_code = response.status_code
    assert status_code == 200, f"Expected status code 200, but got {status_code}"
    response_body = response.json()
    name = response_body.get("name")
    assert name == "TestPet_XML", f"Expected pet name 'TestPet_XML', but got '{name}'"
    tag_id = response_body.get("tags")[0]["id"]
    assert tag_id == 1, f"Expected tag id is 1, but got {tag_id}"
    category_name = response_body.get("category")["name"]
    assert category_name == "Dogs", f"Expected category name 'Dogs', but got '{category_name}'"


def test_api_get_createdpet_detail(test_create_pet_detail):
    pet_id2 = test_create_pet_detail
    response = requests.get(url=f"{base_url}{endpoint}/{pet_id2}")
    assert response.status_code == 200, f"Expected status code is 200, but we got {response.status_code}"
    response_payload = response.json()
    id = response_payload.get("id")
    assert id == pet_id2, f"Expected pet id is {pet_id2}, but we got {id}"
    


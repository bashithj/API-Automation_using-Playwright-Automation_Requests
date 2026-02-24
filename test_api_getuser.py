import pytest, requests
from test_api_create_user import test_api_create_user

base_url = "https://petstore.swagger.io/v2"
endpoint = "/user"
path_paramm = "/{username}"

def test_api_getuser():
    # Pre-requisites before request -- BASE URL, Endpoint, Headers, Auth, request body /Payload
    # Action / sending request--  HTTP METHOD -- GET/POST/PUT/DELETE
    # Response validation / Post request / Post condition --  Response Payload, Status code, Headers, Cookies

    # Pre-requisites
    username = test_api_create_user()

    # Action
    response = requests.get(url=f"{base_url}{endpoint}/{username}")

    # Response Validation
    
    #Response Status Code Validation
    assert response.status_code == 200, f"Expected status code is 200, but we got {response.status_code}"
    print(f"Status Code: {response.status_code}")


    #Response Payload Validation
    response_payload = response.json()
    print("Response Payload:", response_payload)
    resp_username = response_payload.get("username")
    assert resp_username == username, f"Expected username is {username}, but we got {resp_username}"
    email = response_payload.get("email")
    assert email is not None, "Email should not be None"

    #Response Headers Validation
    print(f"Response Headers: {response.headers}")
    print(response.headers.get("date"))
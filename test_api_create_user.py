import pytest, requests
from faker import Faker

fake = Faker()
base_url = "https://petstore.swagger.io/v2"
endpoint = "/user/createWithList"

header = {
    "Content-Type": "application/json"}



request_body = [
  {
    "id": fake.random_int(min=1000, max=9999),
    "username": fake.user_name(),
    "firstName": fake.first_name(),
    "lastName": fake.last_name(),
    "email": fake.email(),
    "password": fake.password(length=10 ),
    "phone": fake.numerify(text="9#########"),
    "userStatus": fake.random_int(min=0, max=1)
  }
]

def test_api_create_user():
    # Pre-requisites before request -- BASE URL, Endpoint, Headers, Auth, request body /Payload
    # Action / sending request--  HTTP METHOD -- GET/POST/PUT/DELETE
    # Response validation / Post request / Post condition --  Response Payload, Status code, Headers, Cookies

    # Action
    response = requests.post(url=f"{base_url}{endpoint}", headers=header, json=request_body)

    # Response Validation
    
    #Response Status Code Validation
    assert response.status_code == 200, f"Expected status code is 200, but we got {response.status_code}"
    print(f"Status Code: {response.status_code}")


    #Response Payload Validation
    response_payload = response.json()
    print("Response Payload:", response_payload)
    code = response_payload.get("code")
    assert code == 200, f"Expected response code is 200, but we got {code}"
    message = response_payload.get("message")
    assert message == "ok", f"Expected message is 'ok', but we got {message}"

    #Response Headers Validation
    print(f"Response Headers: {response.headers}")
    print(response.headers.get("date"))

    #Request Body Logging
    print(f"Created Usernames: {[user['username'] for user in request_body]}")
    print(f"Request Body: {request_body}")
    username =  request_body[0]['username']
    return username


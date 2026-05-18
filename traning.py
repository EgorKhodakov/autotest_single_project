import httpx

from clients.pet.pet_shema import PetSchema

user = {
  "id": 0,
  "username": "Egor",
  "firstName": "string",
  "lastName": "string",
  "email": "str22ing@mail.com",
  "password": "112233",
  "phone": "string",
  "userStatus": 0
}

#response1 = httpx.post('https://petstore.swagger.io/v2/user', json = user)

#print(response1.status_code)

data = {
    ":username" : "Egor",
    "password": "112233",
}

response2 = httpx.get('https://petstore.swagger.io/v2/user/login', params = data)

# print(response2.status_code)
# print(response2.json())
# print(response2.headers.items())

response = httpx.get('https://petstore.swagger.io/v2/pet/1')
pet = PetSchema(**response.json())
resp = response.json()
print(resp)
print(pet.status)
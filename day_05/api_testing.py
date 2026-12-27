

# import requests

# response = requests.get(
#     "https://jsonplaceholder.typicode.com/users"
# )

# print(response.status_code)

# users = response.json()

# print(users)


import requests

response =requests.get(
    "https://jsonplaceholder.typicode.com/users"
)

print(response.status_code)

users =response.json()
print(users)
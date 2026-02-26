import requests
import json

# Swagger JSON URL
url = "https://petstore.swagger.io/v2/swagger.json"

response = requests.get(url)

if response.status_code == 200:
    swagger_data = response.json()
      
    print("\nAvailable Endpoints:\n")
      
    paths = swagger_data.get("paths", {})
      
    for endpoint in paths:
        print(endpoint)
else:
    print("Failed to fetch Swagger JSON")

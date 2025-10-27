import requests
import json

# API endpoint
url = "http://127.0.0.1:8000/api/enhance-prompt/"

# The data you want to send
data = {
    "simple_prompt": "351351"
}

# Send POST request
response = requests.post(url, json=data)

# Print response details
print("Status Code:", response.status_code)
print("Response JSON:")
print(json.dumps(response.json(), indent=4))

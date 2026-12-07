import requests
import markdown
import json
response = requests.get("https://pokeapi.co/api/v2/pokemon/25")
#help(response)
#response.status_code
#response.text
json_data = response.json()
#print(json_data)
print(json.dumps(json_data, indent=2))
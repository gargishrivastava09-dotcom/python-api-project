import requests
url="https://swapi.py4e.com/api/people/1/"
response = requests.get(url,timeout=30)
if response.status_code==200:
    data= response.json()
    print("Name:", data["name"])
    print("Height:", data["height"]) 
    print("mass:", data["mass"])  
else:
    print("request failed") 
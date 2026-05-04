import requests 
import json
import os
os.system('cls||clear')

def get_fruit_info(fruit):
    # the endpoint 
    endpoint = f"http://www.fruityvice.com/api/fruit/{fruit}"

    # make a request in our code! and store the response 
    response = requests.get(endpoint)

    # print(response.text)
    fruit_data = response.json()

    # print(json.dumps(fruit_data, indent=4))

    # grab name 
    name = fruit_data["name"]
    calories = fruit_data["nutritions"]["calories"]
    family = fruit_data["family"]

    print(f"{name} contains {calories} calories.")
    print(f"{name} is in the {family} family.")

get_fruit_info("apple")











# API logic here
import requests

# Electricity price API website
api_url = "https://porssisahkovahti.fi/api/v1/nyt.json"

def get_price():
    response = requests.get(api_url) # GET api response
    print(response.status_code)
     
    if response.status_code == 200: # If successful, get electricity price data
        data = response.json()
        price = data["hinta"]
        response.close() # Close the response
        print(price)
        return price
    else:
        response.close()
        print("API request failed")
        return None # If fail
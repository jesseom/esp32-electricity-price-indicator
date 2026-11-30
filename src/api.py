# API logic here
import requests

# Electricity price API website
api_url = "https://porssisahkovahti.fi/api/v1/nyt.json"

def get_price():
    response = None # Incase error occurs early
    
    try:
        response = requests.get(api_url) # GET api response
        print(response.status_code)
        
        if response.status_code != 200: # Give error and print status code if its not 200
            print("API request failed: ", response.status_code)
            return None
        
        # Get the price and return it if successful
        data = response.json()
        price = data["hinta"]
        return price
    
    except OSError as error: # Network error catching
        print("Network Error: ", error)
        return None # If fail
    
    finally: # Lastly close the response
        if response is not None:
            response.close()
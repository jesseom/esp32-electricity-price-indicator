# Main loop runs here
from pricing import pricing
from mock_data import generate_mock_price
from api import get_price
from leds import display_price_category
from wifi import connect_to_wlan


def main():
    wifi_status = connect_to_wlan() # Connect to wlan

    if not wifi_status: # If cant connect to wifi -> Exit early
        return

    current_price = get_price() # Get electricity price data

    if current_price is None: # If API GET fails -> Exit early
        return

    price_category = pricing(current_price) # Set price category
    display_price_category(price_category) # Turn on correct LED color

    print(f"Electricity price: {current_price} c/kWh")
    print(f"Price category: {price_category}")
    
    
if __name__ == "__main__":
    main()
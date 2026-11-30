from secrets import SSID, PASSWORD
import network
import time

# Function to connect to wlan
def connect_to_wlan():
    wlan = network.WLAN(network.STA_IF) # Setup the wlan interface
    wlan.active(True) # Set wlan active
    wlan.connect(SSID, PASSWORD) # Connect using secret.py values
    time.sleep(3) # Temporary sleep, will fix this later
    if wlan.isconnected():
        print("Connection to wi-fi successful")
        return True # If successful
    else:
        print("Connection to wi-fi failed")
        return False # If unsuccessful
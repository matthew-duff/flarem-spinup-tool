import requests
import json
import os
from pathlib import Path

# API endpoint URL
url = "https://community.tingly.cloud/api/users"







## Get CSRF Token and Cookie!!!










def add_user_login(username, password):
    with open("users.csv", "a") as f:
        f.write(f"{username},{password}\n")


# Common password for all users
password = "Milli3B0bbyB1@ck"

# Set headers
headers = {
    "Content-Type": "application/json",
    "X-CSRF-Token": "sskFW3FPgTUqkgwIsgHFwovEePwMNUATDtSzIRha",
    "Accept": "*/*",
    "Referer": "https://community.tingly.cloud/admin",
    "Origin": "https://community.tingly.cloud",
    "Sec-Fetch-Dest": "empty",
    "Sec-Fetch-Mode": "cors",
    "Sec-Fetch-Site": "same-origin",
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.2 Safari/605.1.15",
    "Cookie": "flarum_session=7jlZGdVofXrZGxS8UTMuXWkGstdQtzOR8x5AkQgq"
}

# Get the directory path where this script is located
script_dir = Path(__file__).parent
# Construct the path to the personalities directory (assuming it's one level up from util)
personalities_dir = script_dir.parent / "personalities"

# Check if the personalities directory exists
if not personalities_dir.exists() or not personalities_dir.is_dir():
    print(f"Error: Directory not found or is not a directory: {personalities_dir}")
    exit(1)

print(f"Scanning directory: {personalities_dir}")

# Iterate through all JSON files in the personalities directory
for json_file in personalities_dir.glob("*.json"):
    username = json_file.stem
    email = f"{username}@mduff.com.au"
    
    print(f"\nAttempting to create user: {username} ({email})...")

    # User data payload for the current persona
    user_data = {
      "data": {
        "attributes": {
          "username": username,
          "email": email,
          "password": password
        }
      }
    }


    # Send the POST request
    try:
        response = requests.post(url, headers=headers, json=user_data)
        
        # Print the response status code
        print(f"  Status Code: {response.status_code}")
        
        # Print the response content (attempt to parse JSON)
        try:
            print(f"  Response JSON: {response.json()}")
            add_user_login(username, password)
        except json.JSONDecodeError:
            print(f"  Response Text: {response.text}")
            
    except requests.exceptions.RequestException as e:
        print(f"  An error occurred for user {username}: {e}")

print("\nUser creation process finished.")

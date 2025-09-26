import requests
import json
import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

# API endpoint URL
base_url = os.getenv("FLARUM_BASE_URL")
if not base_url:
    raise RuntimeError("FLARUM_BASE_URL is not set. Please create a .env with FLARUM_BASE_URL=https://your-flarum.example and credentials.")
url = f"{base_url.rstrip('/')}/api/users"







## Get CSRF Token and Cookie!!!










def add_user_login(username, password):
    with open("users.csv", "a") as f:
        f.write(f"{username},{password}\n")


# Common password for all users (override via .env if desired)
password = os.getenv("DEFAULT_USER_PASSWORD", "ChangeThisPassword!")

# Set headers (you should supply valid CSRF token and session cookie via .env or your runtime)
headers = {
    "Content-Type": "application/json",
    "X-CSRF-Token": os.getenv("FLARUM_CSRF_TOKEN", ""),
    "Accept": "*/*",
    "Referer": f"{base_url}/admin",
    "Origin": base_url,
    "Sec-Fetch-Dest": "empty",
    "Sec-Fetch-Mode": "cors",
    "Sec-Fetch-Site": "same-origin",
    "User-Agent": os.getenv("USER_AGENT", "Mozilla/5.0"),
    "Cookie": os.getenv("FLARUM_COOKIE", "")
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
    email = f"{username}@example.com"
    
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

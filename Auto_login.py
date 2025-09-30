import json
import os

json_file = "config.json"  # aapka JSON filename

# Step 1: Check if file exists
if not os.path.exists(json_file):
    print(f"Error: File '{json_file}' not found!")
    exit(1)

# Step 2: Read and parse JSON safely
try:
    with open(json_file, "r") as file:
        config = json.load(file)
except json.JSONDecodeError:
    print(f"Error: File '{json_file}' is empty or has invalid JSON!")
    exit(1)

# Step 3: Check required keys
if "username" not in config or "password" not in config:
    print("Error: 'username' or 'password' key missing in JSON!")
    exit(1)

# Step 4: Use the credentials
username = config["username"]
password = config["password"]

print(f"Username: {username}")
print(f"Password: {password}")


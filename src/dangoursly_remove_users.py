#!/usr/bin/env python3
import json
import os
import re
from pathlib import Path

import requests

# Load credentials from .env file
env_path = Path(__file__).parent / ".env"
if env_path.exists():
    with open(env_path) as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                key, value = line.split("=", 1)
                os.environ[key.strip()] = value.strip()

# === Configuration ===
BASE_URL = "https://domserver.csse.canterbury.ac.nz"
API = f"{BASE_URL}/api/v4"
USERNAME = os.environ.get("USERNAME", "")
PASSWORD = os.environ.get("PASSWORD", "")

LOGIN_URL = f"https://domserver.csse.canterbury.ac.nz/login"


def main():
    # Create a session so that any cookies (e.g. authentication) are preserved
    session = requests.Session()
    login_resp = session.get(LOGIN_URL)
    login_resp.raise_for_status()

    m = re.search(
        r'<input type="hidden" name="_csrf_token" value="([^"]*)"', login_resp.text
    )
    token = m.group(1) if m else None

    if not token:
        print("Could not get CSRF token")
        return

    print(" Logging in...")
    loggedin_resp = session.post(
        LOGIN_URL,
        data={
            "_csrf_token": token,
            "_username": USERNAME,  # <-- replace with your credentials
            "_password": PASSWORD,  # <-- replace with your credentials
        },
        headers={
            "Content-Type": "application/x-www-form-urlencoded",
            "Referer": LOGIN_URL,
        },
    )
    loggedin_resp.raise_for_status()
    print(" Login success")

    r_users = requests.get(f"{API}/users", auth=(USERNAME, PASSWORD))
    r_users.raise_for_status()
    with open("users.json", "w") as f:
        json.dump(r_users.json(), f, indent=2, sort_keys=True)

    team_only = list(
        filter(lambda u: len(u["roles"]) == 1 and "team" in u["roles"], r_users.json())
    )

    print()
    print("DELETE THESE USERS:")
    team_only_usernames = list(map(lambda u: u["username"], team_only))
    print("", " ".join(team_only_usernames))
    print()
    print("KEEP THESE USERS:")
    all_usernames = list(map(lambda u: u["username"], r_users.json()))
    print("", " ".join(set(all_usernames) - set(team_only_usernames)))
    print()
    print("Delete the 'DELETE THESE USERS' users? [y]: ", end="")
    cmd = input()
    if cmd and cmd not in "yY" and cmd.lower() != "yes":
        print(" Aborted")
        return

    print(" Removing...")
    for u in team_only:
        user_id = u["id"]
        print("", user_id, u["username"])

        delete_url = f"{BASE_URL}/jury/users/{user_id}/delete"
        del_resp = session.post(
            delete_url,
            data={},
            headers={
                "Content-Type": "application/x-www-form-urlencoded",
                "Referer": delete_url,
            },
        )
        del_resp.raise_for_status()

    print(f"Removed {len(team_only)} users.")


if __name__ == "__main__":
    main()

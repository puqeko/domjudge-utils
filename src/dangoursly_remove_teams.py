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

    r_teams = requests.get(f"{API}/teams", auth=(USERNAME, PASSWORD))
    r_teams.raise_for_status()
    with open("teams.json", "w") as f:
        json.dump(r_teams.json(), f, indent=2, sort_keys=True)

    teams = []
    for t in r_teams.json():
        if t["name"] in ("DOMjudge", "Example"):
            continue
        if "1" in t["group_ids"]:
            continue
        teams.append(t)

    all_team_names = list(map(lambda t: t["name"], r_teams.json()))
    team_names = list(map(lambda t: t["name"], teams))

    print()
    print("DELETE THESE TEAMS:")
    print("", ", ".join(team_names))
    print()
    print("KEEP THESE TEAMS:")
    print("", ", ".join(set(all_team_names) - set(team_names)))
    print()
    print("Delete the 'DELETE THESE TEAMS' teams? [y]: ", end="")
    cmd = input()
    if cmd and cmd not in "yY" and cmd.lower() != "yes":
        print(" Aborted")
        return

    print(" Removing...")
    for t in teams:
        team_id = t["id"]
        print("", team_id, t["name"])

        delete_url = f"{BASE_URL}/jury/teams/{team_id}/delete"
        del_resp = session.post(
            delete_url,
            data={},
            headers={
                "Content-Type": "application/x-www-form-urlencoded",
                "Referer": delete_url,
            },
        )
        del_resp.raise_for_status()

    print(f"Removed {len(teams)} teams.")


if __name__ == "__main__":
    main()

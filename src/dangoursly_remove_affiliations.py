#!/usr/bin/env python3
import os
import re
from pathlib import Path

import bs4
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

LOGIN_URL = "https://domserver.csse.canterbury.ac.nz/login"
AFFIL_URL = f"{BASE_URL}/jury/affiliations"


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

    aff_resp = session.get(AFFIL_URL)
    aff_resp.raise_for_status()

    soup = bs4.BeautifulSoup(aff_resp.text, "html.parser")
    table = soup.find("table")
    if not table:
        print("Could not find table")
        return

    data = []
    for row in table.find_all("tr"):
        record = []
        for cell in row.find_all("td"):
            record.append(cell.text.strip())
        data.append(record)

    affils: list[tuple[int, str, str]] = []
    for id, _, short, long, *_ in filter(None, data):
        if int(id) not in (1, 2):
            affils.append((int(id), short, long))

    for id, short, long in affils:
        print("", long)

        delete_url = f"{AFFIL_URL}/{id}/delete"
        del_resp = session.post(
            delete_url,
            data={},
            headers={
                "Content-Type": "application/x-www-form-urlencoded",
                "Referer": delete_url,
            },
        )
        del_resp.raise_for_status()


if __name__ == "__main__":
    main()

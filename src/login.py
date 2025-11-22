import re

import requests


def login_jury(config) -> requests.Session:
    loginurl = f"{config['baseurl']}/login"

    # Create a session so that any cookies (e.g. authentication) are preserved
    session = requests.Session()
    login_resp = session.get(loginurl)
    login_resp.raise_for_status()

    m = re.search(
        r'<input type="hidden" name="_csrf_token" value="([^"]*)"', login_resp.text
    )
    token = m.group(1) if m else None

    if not token:
        raise Exception("Could not get CSRF token")

    print(" Logging in...")
    loggedin_resp = session.post(
        loginurl,
        data={
            "_csrf_token": token,
            "_username": config["auth"][0],
            "_password": config["auth"][1],
        },
        headers={
            "Content-Type": "application/x-www-form-urlencoded",
            "Referer": loginurl,
        },
    )
    loggedin_resp.raise_for_status()
    print(" Login success")

    return session

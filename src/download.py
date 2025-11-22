#!/usr/bin/env python3
import base64
import json
import shutil
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from pathlib import Path

import bs4
import requests

from .login import login_jury


def download_teams(args, config):
    """Fetch and backup all teams and users"""
    r_teams = requests.get(f"{config.baseurl}/api/v4/teams", auth=config.auth)
    r_teams.raise_for_status()
    location = Path(args.output) / f"teams-{datetime.now().isoformat()}.bkup.json"
    with open(location, "w") as f:
        json.dump(r_teams.json(), f, indent=2, sort_keys=True)
    print(location)


def download_users(args, config):
    r_users = requests.get(f"{config.baseurl}/api/v4/users", auth=config.auth)
    r_users.raise_for_status()
    location = Path(args.output) / f"users-{datetime.now().isoformat()}.bkup.json"
    with open(location, "w") as f:
        json.dump(r_users.json(), f, indent=2, sort_keys=True)
    print(location)


def download_affiliations(_args, config):
    session = login_jury(config)
    aff_resp = session.get(f"{config.baseurl}/jury/affiliations")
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

    print(data)


def download_submission(args, config, sub, url, output_dir):
    # Not generalisable to more than python code or more than one submission
    r = requests.get(f"{url}/{sub['id']}/source-code", auth=config.auth)
    (output_dir / sub["id"]).with_suffix(".py").write_text(
        base64.b64decode(r.json()[0]["source"]).decode()
    )
    print(".", end="", flush=True)


def download_submissions(args, config):
    """Download submissions with custom contest ID and output directory"""
    if args.cid < 0:
        print("Must specifiy contest id with --cid")
        return

    output_dir = Path(args.output) / f"contests/{args.cid}/submissions"
    shutil.rmtree(output_dir, ignore_errors=True)
    output_dir.mkdir(exist_ok=True, parents=True)

    url = f"{config.baseurl}/api/v4/contests/{args.cid}/submissions"
    r = requests.get(url, auth=config.auth)
    r.raise_for_status()
    with open(output_dir / "submissions.json", "w") as f:
        f.write(json.dumps(r.json(), indent=2, sort_keys=True))

    submissions = r.json()
    print(f"Getting {len(submissions)} submissions...")

    # Download submissions in parallel
    with ThreadPoolExecutor(max_workers=20) as executor:
        futures = [
            executor.submit(download_submission, args, config, sub, url, output_dir)
            for sub in submissions
        ]
        for future in futures:
            future.result()
    print()
    print(output_dir)


def download_scoreboard(args, config):
    if args.cid < 0:
        print("Must specifiy contest id with --cid")
        return

    r = requests.get(
        f"{config.baseurl}/api/v4/contests/{args.cid}/scoreboard", auth=config.auth
    )
    r.raise_for_status()
    path = Path(args.output) / f"contests/{args.cid}/scoreboard.json"
    with open(path, "w") as f:
        f.write(json.dumps(r.json(), indent=2, sort_keys=True))
    print(path)

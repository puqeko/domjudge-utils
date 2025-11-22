#!/usr/bin/env python3
from pathlib import Path

import bs4


def add_affiliations(baseurl, auth):
    session = login_jury(baseurl, auth)
    aff_resp = session.get(f"{baseurl}/jury/affiliations")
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
    have_shorts = set()
    have_schools = set()
    for id, _, short, long, *_ in filter(None, data):
        have_shorts.add(short)
        have_schools.add(long)
        if int(id) not in (1, 2):
            affils.append((int(id), short, long))

    schools: list[str] = sorted(
        set(filter(None, map(str.strip, open("schools.txt").readlines())))
    )

    # Determine shortnames
    seen = set()
    resolved = []
    for school in schools:
        short = school.split()[0] + "".join(s[0].upper() for s in school.split()[1:])
        if short in seen:
            print(f"Duplicate shortname: {short}")
            return
        if short in have_shorts:
            print(f"Duplicate shortname: {short}")
            return
        if school in have_schools:
            print(f"Duplicate school: {school}")
            return
        resolved.append((short, school))
        seen.add(short)
        print(short, "=>", school)

    print()
    print("Proceed? [y]: ")
    ans = input()

    if ans and ans not in "yY" and ans.lower() != "yes":
        print(" Aborted")
        return

    print(" Adding...")

    add_url = f"{AFFIL_URL}/add"
    for short, school in resolved:
        print("", short, school)
        add_resp = session.post(
            add_url,
            data={
                "team_affiliation[shortname]": short,
                "team_affiliation[name]": school,
            },
            headers={
                "Content-Type": "application/x-www-form-urlencoded",
                "Referer": add_url,
            },
        )
        add_resp.raise_for_status()


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Fetch real GitHub stats for ahmedmaghrabyelgendy, redraw cards."""
import json, os, urllib.request, datetime
import make_cards

USER = "ahmedmaghrabyelgendy"
req = urllib.request.Request(f"https://api.github.com/users/{USER}",
                             headers={"Accept": "application/vnd.github+json",
                                      "User-Agent": "profile-readme-bot"})
with urllib.request.urlopen(req, timeout=30) as r:
    u = json.load(r)
data = {"public_repos": u["public_repos"], "followers": u["followers"],
        "following": u["following"],
        "updated": datetime.date.today().isoformat()}
path = os.path.join(os.path.dirname(__file__), "..", "assets", "stats.json")
with open(path, "w") as f:
    json.dump(data, f, indent=2)
make_cards.main()
print(data)

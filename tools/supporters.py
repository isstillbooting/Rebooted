"""
Coffee members: fetches Rebooted's supporters from Buy Me a Coffee and writes supporters.json
with ONLY names. No emails, amounts or messages ever leave Buy Me a Coffee.

  - Members: active memberships, with their level. Rebooted's levels on Buy Me a Coffee:
      Lifetime VIP Member (lifetime access), VIP Member ($10/month), Member ($5/month).
    Every level's reward is "Listed as supporter in the Rebooted app", so members are listed by level.
  - Supporters: one-time coffees, only the ones who chose to show it publicly.
  - Anyone in supporters-hide.txt (one name per line) is left out, for people who ask.

Run by .github/workflows/supporters.yml with the BMC_TOKEN secret. Only uses Python's own library.
"""
import datetime
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request

API = "https://developers.buymeacoffee.com/api/v1/"
OUT = "supporters.json"
HIDE = "supporters-hide.txt"
NO_NAME = {"", "someone", "anonymous", "a supporter"}


def pages(path, params):
    """Every item from a paginated list (it stops on the last page or on 'no data')."""
    url = API + path + "?" + urllib.parse.urlencode(params)
    seen = 0
    while url and seen < 100:
        seen += 1
        request = urllib.request.Request(url, headers={
            "Authorization": "Bearer " + TOKEN,
            "User-Agent": "Rebooted-coffee-members",
            "Accept": "application/json",
        })
        try:
            with urllib.request.urlopen(request, timeout=30) as response:
                data = json.load(response)
        except urllib.error.HTTPError as error:
            if error.code == 404:  # Buy Me a Coffee answers 404 when the list is empty.
                return
            raise
        if not isinstance(data, dict) or not isinstance(data.get("data"), list):
            return
        yield from data["data"]
        url = data.get("next_page_url")
        if url and params and "status=" not in url and "status" in params:
            url += "&status=" + params["status"]


def name_of(item, *fields):
    for field in fields:
        value = item.get(field)
        if isinstance(value, str) and value.strip():
            return " ".join(value.split())[:40]
    return ""


def hidden_flag(item):
    """True if Buy Me a Coffee marks this person as private / hidden."""
    for field in ("support_visibility", "subscription_visibility", "visibility"):
        if field in item and str(item[field]).strip().lower() in ("0", "private", "false"):
            return True
    for field in ("is_hidden", "subscription_hidden", "is_private"):
        if str(item.get(field, "")).strip().lower() in ("1", "true"):
            return True
    return False


def tier_of(item):
    """'lifetime', 'vip' or 'member': from the level's name if Buy Me a Coffee sends it, else from the price."""
    level = ""
    for field in ("membership_level_name", "subscription_level_name", "level_name", "membership_name",
                  "subscription_name", "tier_name", "membership_level", "level"):
        value = item.get(field)
        if isinstance(value, dict):
            value = value.get("name") or value.get("title") or ""
        if isinstance(value, str) and value.strip():
            level = value.lower()
            break
    if "lifetime" in level or str(item.get("subscription_duration_type", "")).lower() == "lifetime":
        return "lifetime"
    if "vip" in level:
        return "vip"
    if level:
        return "member"
    try:  # No level name: $10 a month or more is VIP.
        price = float(item.get("subscription_coffee_price") or 0) * float(item.get("subscription_coffee_num") or 1)
    except (TypeError, ValueError):
        price = 0
    return "vip" if price >= 10 else "member"


def add(names, name, hide):
    if name.lower() in NO_NAME or name.lower() in hide:
        return
    if name.lower() not in (n.lower() for n in names):
        names.append(name)


TOKEN = os.environ.get("BMC_TOKEN", "").strip()
if not TOKEN:
    sys.exit("BMC_TOKEN is missing: add it under Settings -> Secrets and variables -> Actions.")

hide = set()
if os.path.exists(HIDE):
    with open(HIDE, encoding="utf-8") as f:
        hide = {line.strip().lower() for line in f if line.strip() and not line.startswith("#")}

members = []  # [{"name": ..., "tier": "lifetime" | "vip" | "member"}]
member_names = []
shown_fields = False
for item in pages("subscriptions", {"status": "active"}):
    if not shown_fields:
        # Field NAMES only (never values: the Actions log can be public), to see what Buy Me a Coffee sends.
        print("Membership fields:", ", ".join(sorted(item.keys())))
        shown_fields = True
    if hidden_flag(item):
        continue
    name = name_of(item, "payer_name", "supporter_name", "member_name")
    before = len(member_names)
    add(member_names, name, hide)
    if len(member_names) > before:
        members.append({"name": name, "tier": tier_of(item)})

# Highest level first: Lifetime VIP, then VIP, then Member.
order = {"lifetime": 0, "vip": 1, "member": 2}
members.sort(key=lambda m: order.get(m["tier"], 3))

supporters = []
for item in pages("supporters", {}):
    if not hidden_flag(item):
        name = name_of(item, "supporter_name", "payer_name")
        if name.lower() not in (m.lower() for m in member_names):  # Members are listed once, as members.
            add(supporters, name, hide)

old = {}
if os.path.exists(OUT):
    with open(OUT, encoding="utf-8") as f:
        try:
            old = json.load(f)
        except ValueError:
            old = {}

if old.get("members") == members and old.get("supporters") == supporters:
    print(f"No change: {len(members)} members, {len(supporters)} supporters.")
    sys.exit(0)

with open(OUT, "w", encoding="utf-8") as f:
    json.dump({
        "updated": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "members": members,
        "supporters": supporters,
    }, f, ensure_ascii=False, indent=2)
    f.write("\n")
tiers = {t: sum(1 for m in members if m["tier"] == t) for t in ("lifetime", "vip", "member")}
print(f"Saved: {len(members)} members ({tiers['lifetime']} lifetime VIP, {tiers['vip']} VIP, {tiers['member']} member), {len(supporters)} supporters.")

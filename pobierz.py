"""Pobiera nadchodzące turnieje CS2 (rangi S i A) z BALLDONTLIE i zapisuje je w turnieje.json.

Klucz jest tylko w sekrecie repozytorium BALLDONTLIE_KEY. Skrypt nigdzie go nie wypisuje.
"""
import datetime as dt
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request

API = "https://api.balldontlie.io/cs/v1/"
FILE = "turnieje.json"
MAX_PAGES = 8
PAUSE = 12.5  # darmowy limit: 5 zapytań na minutę
TIERS = {"s": 1, "a": 2}


class NoRedirect(urllib.request.HTTPRedirectHandler):
    """Klucz nie może trafić pod inny adres."""

    def redirect_request(self, *args):
        return None


def client(key):
    opener = urllib.request.build_opener(NoRedirect)

    def get(query):
        for _ in range(3):
            time.sleep(PAUSE)
            request = urllib.request.Request(API + query, headers={"Authorization": key, "User-Agent": "FoxMetric"})
            try:
                with opener.open(request, timeout=30) as answer:
                    return json.load(answer)
            except urllib.error.HTTPError as e:
                if e.code == 401:
                    sys.exit("BALLDONTLIE odrzucilo klucz: popraw sekret BALLDONTLIE_KEY")
                if e.code != 429 and e.code < 500:
                    raise RuntimeError(f"HTTP {e.code}") from None
                time.sleep(60)
            except (urllib.error.URLError, TimeoutError):
                time.sleep(20)
        raise RuntimeError("zrodlo nie odpowiada")

    return get


def day(text):
    found = re.match(r"\d{4}-\d{2}-\d{2}", text or "")
    return found[0] if found else None


def is_ahead(t, start):
    state = t.get("status_state")
    if state in ("final", "canceled", "abandoned"):
        return False
    end = day(t.get("end_date")) or day(t.get("start_date"))
    return end >= start if end else state in ("scheduled", "in_progress", "postponed", "delayed", "suspended")


def tidy(t):
    text = lambda k: (t.get(k) or "").strip()[:200] or None
    return {
        "id": t["id"], "name": text("name"), "tier": TIERS[t["tier"].strip().lower()],
        "start": day(t.get("start_date")), "end": day(t.get("end_date")),
        "prize": t.get("prize_pool") or None, "currency": text("prize_pool_currency"),
        "city": text("location"), "country": text("country"), "online": t.get("is_online"), "state": text("status_state"),
    }


def tournaments(get, start):
    """Najnowsze wpisy są pierwsze; dwie strony bez przyszłych turniejów kończą szukanie."""
    found, cursor, empty = {}, None, 0
    for _ in range(MAX_PAGES):
        answer = get("tournaments?per_page=100" + (f"&cursor={cursor}" if cursor else ""))
        ahead = [t for t in answer["data"] if is_ahead(t, start)]
        found.update({t["id"]: tidy(t) for t in ahead if (t.get("tier") or "").strip().lower() in TIERS and t.get("name")})
        empty = 0 if ahead else empty + 1
        before, cursor = cursor, answer.get("meta", {}).get("next_cursor")
        if not cursor or cursor == before or empty == 2:
            break
    return sorted(found.values(), key=lambda t: (t["start"] is None, t["start"] or "", t["name"]))


def build(get, old, now):
    known = {t["id"]: t.get("teams") for t in old.get("list", [])}
    result = tournaments(get, (now - dt.timedelta(days=1)).strftime("%Y-%m-%d"))
    if not result and known:
        raise RuntimeError("zrodlo oddalo pusta liste, zostaje poprzednia")
    for t in result:
        try:
            names = {(x.get("name") or "").strip() for x in get(f"tournament_teams?tournament_id={t['id']}")["data"]}
            t["teams"] = sorted(names - {""}, key=str.lower)
        except (RuntimeError, KeyError, ValueError) as e:
            print(f"druzyny turnieju {t['id']}: {e}")
            t["teams"] = known.get(t["id"])
    return {"updated": int(now.timestamp()), "source": "BALLDONTLIE", "list": result}


def main():
    key = os.environ.get("BALLDONTLIE_KEY", "").strip()
    if not key:
        sys.exit("Brak sekretu BALLDONTLIE_KEY (Settings > Secrets and variables > Actions)")
    try:
        with open(FILE, encoding="utf-8") as f:
            old = json.load(f)
    except FileNotFoundError:
        old = {}
    data = build(client(key), old, dt.datetime.now(dt.timezone.utc))
    with open(FILE, "w", encoding="utf-8", newline="\n") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
        f.write("\n")
    print(f"zapisano turniejow: {len(data['list'])}")


if __name__ == "__main__":
    main()

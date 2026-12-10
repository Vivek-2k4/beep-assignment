"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json, re

CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}

def load(path="data/jobs.json"):
    with open(path) as f:
        return json.load(f)

def normalize_city(city):
    c = city.strip()
    return CITY_ALIASES.get(c.lower(), c.title())

def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = experience.lower()
    if re.search(r"\bfreshers?\b|\bintern(ship)?s?\b", e):
        return 0
    nums = re.findall(r"\d+", e)
    return min(map(int, nums)) if nums else None

def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1

def dedupe(jobs):
    """Remove the same post listed twice (same company + title + city)."""
    seen, out = set(), []
    for j in jobs:
        k = (j["company"].strip().lower(), j["title"].strip().lower(), normalize_city(j["city"]))
        if k not in seen:
            seen.add(k)
            out.append(j)
    return out

def _clean(jobs, fresher_only):
    """Filter, sort newest first, then dedupe, so the newest matching copy is kept."""
    if fresher_only:
        jobs = [j for j in jobs if is_fresher(j)]
    jobs = sorted(jobs, key=lambda j: j["posted_on"], reverse=True)
    return [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs)]

def fresher_feed(jobs):
    return _clean(jobs, True)

def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Cleaned posts, newest first. City accepts aliases; role matches part of the title."""
    out = _clean(jobs, fresher_only)
    if city and city.strip():
        wanted = normalize_city(city)
        out = [j for j in out if j["city"] == wanted]
    if role_contains and role_contains.strip():
        text = role_contains.strip().lower()
        out = [j for j in out if text in j["title"].lower()]
    return out

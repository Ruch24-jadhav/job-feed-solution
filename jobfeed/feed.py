"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json, os, re

DEFAULT_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "jobs.json")

# Keys are lowercase: lookups lowercase the input first.
CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}

def load(path=DEFAULT_PATH):
    with open(path) as f:
        return json.load(f)

def normalize_city(city):
    c = " ".join(city.split())  # trim + collapse inner spaces
    return CITY_ALIASES.get(c.lower(), c.title())

def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = experience.lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    return min(int(n) for n in nums) if nums else None  # "0-2 yrs" -> 0, "1-3 years" -> 1

def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1

def _key(job):
    """Identity of a post: company + title + city, ignoring case, spacing and city aliases."""
    clean = lambda s: " ".join(s.split()).casefold()
    return (clean(job["company"]), clean(job["title"]), normalize_city(job["city"]).casefold())

def dedupe(jobs):
    """Remove the same post listed twice (same company + title + city). The URL is not part of the key,
    so tracking params like ?utm_source=... cannot create duplicates. First listing wins."""
    seen, out = set(), []
    for j in jobs:
        k = _key(j)
        if k not in seen:
            seen.add(k)
            out.append(j)
    return out

def fresher_feed(jobs):
    return [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs) if is_fresher(j)]

def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Clean the jobs, filter them, return newest first.
    city: matched after normalising, so 'bangalore' finds 'Bengaluru'. role_contains: case-insensitive
    substring of the title. fresher_only=False returns every (deduped) post."""
    results = [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs)]
    if fresher_only:
        results = [j for j in results if is_fresher(j)]
    if city and city.strip():
        want = normalize_city(city)
        results = [j for j in results if j["city"] == want]
    if role_contains and role_contains.strip():
        needle = " ".join(role_contains.split()).casefold()
        results = [j for j in results if needle in " ".join(j["title"].split()).casefold()]
    return sorted(results, key=lambda j: j.get("posted_on") or "", reverse=True)

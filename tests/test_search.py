from jobfeed.feed import load, search, fresher_feed, is_fresher

JOBS = load()

def test_search_defaults_to_fresher_only_newest_first():
    r = search(JOBS)
    assert r and all(is_fresher(j) for j in r)
    dates = [j["posted_on"] for j in r]
    assert dates == sorted(dates, reverse=True)

def test_search_city_and_role_ignore_case_and_aliases():
    assert all(j["city"] == "Bengaluru" for j in search(JOBS, city="bangalore"))
    assert all("analyst" in j["title"].lower() for j in search(JOBS, role_contains="ANALYST"))

def test_search_fresher_only_false_returns_more():
    assert len(search(JOBS, fresher_only=False)) > len(search(JOBS))

def test_search_matches_fresher_feed_when_unfiltered():
    assert {j["id"] for j in search(JOBS)} == {j["id"] for j in fresher_feed(JOBS)}

def test_http_endpoint():
    from app import app
    r = app.test_client().get("/jobs?city=Pune&q=analyst")
    assert r.status_code == 200
    body = r.get_json()
    assert body["count"] == len(body["jobs"]) and all(j["city"] == "Pune" for j in body["jobs"])

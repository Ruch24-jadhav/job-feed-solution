# job-feed-starter (practice repo for a hiring task)

A small Python job feed. `jobfeed/feed.py` cleans `data/jobs.json` (325 fictional posts) into a fresher-only feed.
Run the tests: `pip install pytest && pytest -q`. Three tests fail today. See `ISSUE.md`.


# job-feed-solution

Fix-and-extend solution for the Beep hiring task (Backend track).

- **Live API:** https://job-feed-solution-clrr.onrender.com/jobs?city=Pune&q=analyst
  (free plan, first load can take 30-60 seconds)
- **What changed and why:** see `NOTES.md`
- **Code:** `jobfeed/feed.py` (cleaning + `search()`), `app.py` (Flask endpoint `GET /jobs`)

## Run it locally
pip install -r requirements.txt
pytest -q          # 8 tests pass
gunicorn app:app   # or: flask --app app run

## Endpoint
GET /jobs?city=Pune&q=analyst&fresher_only=true
Returns JSON with `count` and `jobs`, newest first. Add `fresher_only=false` to include all posts.

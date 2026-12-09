# NOTES
- **Broke:** `normalize_city` was case-sensitive ("Bangalore"/"PUNE" skipped the alias/format step); `min_years` took the LAST number, so "0-2 yrs" -> 2 and "1-3 years" -> 3 and real freshers were dropped; `dedupe` compared raw strings so "Pune"/"pune" and "Data Analyst"/"DATA ANALYST" counted as different posts.
- **Changed:** lowercase alias lookup + whitespace cleanup; `min_years` now takes the smallest number; `dedupe` key is casefolded company+title+normalised city (URL not in key, so ?utm_ params can't create duplicates). 325 posts -> 231 unique -> 164 fresher posts.
- **Added (backend track):** `search(jobs, city, role_contains, fresher_only=True)` in `jobfeed/feed.py` (newest first) and Flask `GET /jobs?city=&q=&fresher_only=` in `app.py`. Extra tests in `tests/test_search.py`; original tests untouched.
- **Threw away:** no frontend page, no database, no pagination/auth. I kept the "first listing wins" rule for duplicates rather than keeping the newest one.
- **Not done / caveats:** data has odd rows (e.g. "Senior Software Engineer" marked "Fresher"); I kept them since the rule is based on the experience field only.
- Deployed on Render: https://job-feed-solution-clrr.onrender.com (free plan, first load can take 30-60 seconds). Built with AI help. Did not build the frontend track, add pagination, or test on a real phone.

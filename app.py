"""GET /jobs?city=Pune&q=analyst  ->  JSON list of fresher jobs, newest first."""
from flask import Flask, jsonify, request
from jobfeed.feed import load, search

app = Flask(__name__)
JOBS = load()

def _truthy(v):
    return str(v).strip().lower() in ("1", "true", "yes", "y")

@app.get("/")
def index():
    return jsonify(message="Try /jobs?city=Pune&q=analyst  (add &fresher_only=false for all posts)")

@app.get("/jobs")
def jobs():
    fresher_only = not (request.args.get("fresher_only") is not None and not _truthy(request.args["fresher_only"]))
    results = search(JOBS, city=request.args.get("city"), role_contains=request.args.get("q"), fresher_only=fresher_only)
    return jsonify(count=len(results), jobs=results)

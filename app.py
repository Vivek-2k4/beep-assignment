from pathlib import Path

from flask import Flask, jsonify, request

from jobfeed.feed import load, search

app = Flask(__name__)
JOBS = load(Path(__file__).parent / "data" / "jobs.json")


@app.get("/jobs")
def jobs():
    return jsonify(search(JOBS, city=request.args.get("city"), role_contains=request.args.get("q")))

if __name__ == "__main__":
    app.run(debug=True)
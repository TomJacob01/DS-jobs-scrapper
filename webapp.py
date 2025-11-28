#!/usr/bin/env python3
"""
webapp.py

Flask web server to:
- Display the jobs table from data/jobs.csv
- Download the CSV file
- Show a countdown timer until next scrape
"""

import csv
import os
from datetime import datetime, timedelta

from flask import Flask, render_template_string, send_file, abort

DATA_DIR = "data"
CSV_PATH = os.path.join(DATA_DIR, "jobs.csv")
SCRAPE_INTERVAL_HOURS = 12

app = Flask(__name__)


def read_jobs():
    if not os.path.exists(CSV_PATH):
        return []
    with open(CSV_PATH, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def next_run_time():
    if not os.path.exists(CSV_PATH):
        return datetime.utcnow() + timedelta(hours=SCRAPE_INTERVAL_HOURS)
    last = datetime.fromtimestamp(os.path.getmtime(CSV_PATH))
    return last + timedelta(hours=SCRAPE_INTERVAL_HOURS)


HTML = """
<!DOCTYPE html>
<html>
<head>
<title>DS Jobs Scraper</title>
<style>
  body { font-family: Arial; margin: 2rem; }
  table { border-collapse: collapse; width: 100%; margin-top: 20px; }
  th, td { border: 1px solid #ccc; padding: 8px; }
  th { background: #f0f0f0; }
</style>
</head>
<body>

<h1>Data Scientist Jobs in Israel</h1>

<p>Next scrape in: <span id="timer">loading...</span></p>
<p><a href="/download">Download CSV</a></p>

{% if jobs %}
<table>
  <tr>
    <th>Job Title</th>
    <th>Company</th>
    <th>Location</th>
    <th>Degree Required</th>
    <th>Years Exp</th>
    <th>Link</th>
  </tr>
  {% for job in jobs %}
  <tr>
    <td>{{ job.job_title }}</td>
    <td>{{ job.company }}</td>
    <td>{{ job.location }}</td>
    <td>{{ job.degree_required }}</td>
    <td>{{ job.years_experience }}</td>
    <td><a href="{{ job.job_link }}" target="_blank">Open</a></td>
  </tr>
  {% endfor %}
</table>
{% else %}
<p>No data collected yet.</p>
{% endif %}

<script>
const target = new Date("{{ next_run }}").getTime();
setInterval(function() {
  const now = new Date().getTime();
  let diff = target - now;

  if (diff <= 0) {
    document.getElementById("timer").innerHTML = "Due now";
    return;
  }

  let h = Math.floor(diff / (1000*60*60));
  let m = Math.floor((diff % (1000*60*60)) / (1000*60));
  let s = Math.floor((diff % (1000*60)) / 1000);

  document.getElementById("timer").innerHTML = `${h}h ${m}m ${s}s`;
}, 1000);
</script>

</body>
</html>
"""


@app.route("/")
def index():
    return render_template_string(
        HTML,
        jobs=read_jobs(),
        next_run=next_run_time().isoformat()
    )


@app.route("/download")
def download():
    if not os.path.exists(CSV_PATH):
        abort(404, "CSV does not exist yet.")
    return send_file(CSV_PATH, as_attachment=True)


if __name__ == "__main__":
    app.run(debug=True)

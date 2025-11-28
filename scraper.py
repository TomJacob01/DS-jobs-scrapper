#!/usr/bin/env python3
"""
scraper.py

Collects Data Scientist job postings in Israel from LinkedIn’s public job pages
and appends them to data/jobs.csv.

Fields collected:
- job_title
- company
- location
- degree_required
- years_experience
- job_link
"""

import csv
import os
import re
import time
from datetime import datetime
from typing import List, Dict

import requests
from bs4 import BeautifulSoup

# ---- Configuration ----

SEARCH_URL = "https://www.linkedin.com/jobs/search"

SEARCH_PARAMS = {
    "keywords": "Data Scientist",
    "location": "Israel",
    "position": "1",
    "pageNum": "0"
}

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/129.0 Safari/537.36"
    )
}

DATA_DIR = "data"
CSV_PATH = os.path.join(DATA_DIR, "jobs.csv")

MAX_JOBS = 30
REQUEST_DELAY = 1.0


# ---- Degree & Experience Extraction Helpers ----

DEGREE_PATTERNS = [
    ("PhD", re.compile(r"\b(phd|doctorate)\b", re.IGNORECASE)),
    ("Master's", re.compile(r"\b(m\.?sc|msc|master'?s)\b", re.IGNORECASE)),
    ("Bachelor's", re.compile(r"\b(b\.?sc|bsc|bachelor'?s)\b", re.IGNORECASE))
]

YEARS_PATTERNS = [
    re.compile(r"(\d+)\+?\s+years?\s+of

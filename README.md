# DS Jobs Scraper

A system that automatically collects Data Scientist job postings in Israel from LinkedIn’s public job pages and stores them in a structured CSV file.  
A Flask web server allows viewing the data, downloading the CSV, and showing a countdown until the next scrape.

---

## 📌 Features

- Scrapes LinkedIn public job search pages (Data Scientist, Israel)
- Extracts:
  - Job Title  
  - Company  
  - Location  
  - Degree Requirement  
  - Years of Experience  
  - Job Link  
- Saves data to `data/jobs.csv` (automatically created)
- Flask web interface:
  - Displays job table  
  - Download CSV  
  - Countdown until next scheduled scrape  
- Easy to automate every 12–24 hours with Task Scheduler (Windows) or cron (Linux/macOS)

---

## 📦 Installation

1. Clone the repository:

   git clone https://github.com/TomJacob01/DS-jobs-scrapper.git  
   cd DS-jobs-scrapper

2. Install dependencies:

   pip install -r requirements.txt

3. Create the data folder (if it doesn't exist):

   mkdir data

---

## 🧹 Scraper Usage

Run the scraper:

   python scraper.py

This generates or updates:

   data/jobs.csv

Each run appends new collected data, allowing you to track how listings evolve over time.

---

## 🌐 Run the Web Server

Start the Flask app:

   python webapp.py

Open in your browser:

   http://127.0.0.1:5000/

You will see:

- Full job table  
- Link to download `jobs.csv`  
- Countdown to next scheduled run  

---

## 🔁 Automation (Recommended)

### Windows (Task Scheduler)

Schedule it to run every 12–24 hours, e.g.:

   python C:\path\to\DS-jobs-scrapper\scraper.py

### Linux/macOS (cron)

Run every 12 hours:

   0 */12 * * * /usr/bin/python3 /path/to/scraper.py

---

## ⚠ Notes

- This project scrapes LinkedIn public job pages **for educational purposes only**.
- HTML structure may change, requiring updates to the selectors.
- No LinkedIn API is used.
- Make sure not to overload LinkedIn’s servers (the script includes polite delays).

---

## 👍 Created for educational and data engineering practice.

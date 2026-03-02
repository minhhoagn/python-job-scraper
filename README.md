# Python Job Listings Scraper

## Project Overview
This project is part of the [roadmap.sh Python Data Science career path](https://roadmap.sh/projects/job-listings-scraper). It demonstrates a complete data pipeline: from scraping unstructured web data to performing basic data analysis and visualization.

## Features
- **Web Scraping:** Uses `BeautifulSoup` to extract titles, companies, locations, and links from the [Fake Python Jobs](https://realpython.github.io/fake-jobs/) site.
- **Data Cleaning:** Processes raw HTML text into a clean CSV format.
- **Data Analysis:** Utilizes `Pandas` to identify hiring trends and top locations.
- **Visualization:** Generates a bar chart using `Matplotlib` to visualize the job market distribution.

## Technologies Used
- **Python 3.12**
- **Requests:** For fetching webpage content.
- **BeautifulSoup4:** For HTML parsing.
- **Pandas:** For data manipulation and analysis.
- **Matplotlib:** For creating data visualizations.

## How to Run

1. **Clone the repository:**
   ```bash
   git clone https://github.com/YOUR_USERNAME/python-job-scraper.git
   cd python-job-scraper
   ```

2. **Set up a Virtual Environment:**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the Scraper:**
   ```bash
   python scraper.py
   ```

5. **Run the Analysis:**
   ```bash
   python analysis.py
   ```

## Data Insights
Below is a visualization of the top 10 hiring locations found during the scrape:

![Top 10 Hiring Locations](chart.png)

## Project Link
[https://roadmap.sh/projects/job-listings-scraper](https://roadmap.sh/projects/job-listings-scraper)
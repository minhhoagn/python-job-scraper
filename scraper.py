import requests
from bs4 import BeautifulSoup
import csv

def scrape_jobs():
    url = "https://realpython.github.io/fake-jobs/"
    response = requests.get(url)
    soup = BeautifulSoup(response.content, "html.parser")
    
    results = soup.find(id="ResultsContainer")
    job_elements = results.find_all("div", class_="card-content")
    
    scraped_data = []

    for job_element in job_elements:
        title_element = job_element.find("h2", class_="title")
        company_element = job_element.find("h3", class_="company")
        location_element = job_element.find("p", class_="location")
        link_url = job_element.find_all("a")[1]["href"]
        
        scraped_data.append({
            "Job Title": title_element.text.strip(),
            "Company": company_element.text.strip(),
            "Location": location_element.text.strip(),
            "URL": link_url
        })

    # Save to CSV
    keys = scraped_data[0].keys()
    with open('python_jobs.csv', 'w', newline='', encoding='utf-8') as output_file:
        dict_writer = csv.DictWriter(output_file, fieldnames=keys)
        dict_writer.writeheader()
        dict_writer.writerows(scraped_data)
    
    print(f"Done! Saved {len(scraped_data)} jobs to python_jobs.csv")

if __name__ == "__main__":
    scrape_jobs()
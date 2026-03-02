import pandas as pd
import matplotlib.pyplot as plt

def analyze_jobs():
    # 1. Load the data
    try:
        df = pd.read_csv('python_jobs.csv')
    except FileNotFoundError:
        print("Error: python_jobs.csv not found. Run scraper.py first!")
        return

    # 2. Basic Stats
    print(f"Total Jobs Analyzed: {len(df)}")
    
    # 3. Top 10 Locations
    top_locations = df['Location'].value_counts().head(10)
    print("\n--- Top 10 Locations ---")
    print(top_locations)

    # 4. Visualization: Bar Chart of Locations
    plt.figure(figsize=(10, 6))
    top_locations.plot(kind='bar', color='skyblue', edgecolor='black')
    plt.title('Top 10 Cities for Python Jobs', fontsize=14)
    plt.xlabel('City', fontsize=12)
    plt.ylabel('Number of Postings', fontsize=12)
    plt.xticks(rotation=45)
    plt.tight_layout()
    
    # Save the chart as an image for your GitHub README
    plt.savefig('job_location_trends.png')
    print("\nChart saved as 'job_location_trends.png'")
    
    plt.show()

if __name__ == "__main__":
    analyze_jobs()
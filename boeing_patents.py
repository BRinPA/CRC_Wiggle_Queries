import requests
import urllib.parse
import json
import csv
import time

# --- Configuration ---
ACCESS_TOKEN = 'AIzaSyBgJ4uNNNQdDBWfgX2SZSTHon4dZNgBRkQ'
CSE_ID = '952ce20c68cbb07c9'
SEARCH_TERM = '"The Boeing Company" site:patents.google.com'
START_DATE = '20200101'
END_DATE = '20251231'
OUTPUT_CSV_FILE = 'boeing_patents.csv'
RESULTS_PER_PAGE = 10
MAX_PAGES = 10 # API limit is 100 results total (10 pages * 10 results/page)

def search_patents():
    """
    Searches for patents using the Google Custom Search API, handling pagination,
    and saves the results to a CSV file.
    """
    all_patents = []
    print(f"Starting patent search for '{SEARCH_TERM}'...")

    # Construct the sort parameter for date range
    sort_by_date = f"date:r:{START_DATE}:{END_DATE}"

    # Loop through pages to get up to 100 results
    for page in range(MAX_PAGES):
        start_index = page * RESULTS_PER_PAGE + 1
        print(f"Fetching page {page + 1} (results {start_index}-{start_index + RESULTS_PER_PAGE - 1})...")

        try:
            # Construct the URL for the API request
            params = {
                'key': ACCESS_TOKEN,
                'cx': CSE_ID,
                'q': SEARCH_TERM,
                'sort': sort_by_date,
                'start': start_index,
                'num': RESULTS_PER_PAGE
            }
            url = f"https://www.googleapis.com/customsearch/v1?{urllib.parse.urlencode(params)}"

            # Make the API request
            response = requests.get(url, headers={'Accept': 'application/json'})
            response.raise_for_status()  # Raise an exception for bad status codes (4xx or 5xx)

            data = response.json()

            # Check if there are items in the response
            if "items" not in data:
                print("No more results found. Ending search.")
                break

            # Add the found items to our list
            all_patents.extend(data["items"])

            # A short delay to be respectful to the API
            time.sleep(0.5)

        except requests.exceptions.RequestException as e:
            print(f"An error occurred during the API request: {e}")
            break
        except json.JSONDecodeError:
            print("Failed to parse JSON response from the API.")
            break

    # Write the collected patents to a CSV file
    if not all_patents:
        print("No patents were found matching the criteria.")
        return

    print(f"\nFound a total of {len(all_patents)} patents. Writing to {OUTPUT_CSV_FILE}...")
    try:
        with open(OUTPUT_CSV_FILE, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            # Write the header
            writer.writerow(['Title', 'Link', 'Snippet'])
            # Write the patent data
            for item in all_patents:
                title = item.get('title', 'N/A')
                link = item.get('link', 'N/A')
                snippet = item.get('snippet', 'N/A')
                writer.writerow([title, link, snippet])
        print("Data has been written successfully.")
    except IOError as e:
        print(f"An error occurred while writing to the CSV file: {e}")


if __name__ == '__main__':
    search_patents()

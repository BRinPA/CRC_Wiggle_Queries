import requests
import urllib
import urllib.parse
import time
import json
import csv

access_token = 'AIzaSyBgJ4uNNNQdDBWfgX2SZSTHon4dZNgBRkQ'
cse_id = '952ce20c68cbb07c9'
#cse_id = '51e382f2b43154b25'

start = 1

search_text = "\"Anduril Industries Inc.\" site:patents.google.com"
# &tbm=pts sets you on the patent search
url = 'https://www.googleapis.com/customsearch/v1?key='+access_token+'&cx='+cse_id+'&start='+str(start)+'&num=10&q='+ urllib.parse.quote(search_text)


headers = {'Accept': 'application/json'}

response = requests.get(url, headers=headers)

# Check the response status
if response.status_code == 200:
    # Parse the response
    data = response.json()

    # Print the response data to see the actual structure
    print(json.dumps(data, indent=4))

    # Open a CSV file to write the results
    with open('Anduril_patents.csv', mode='w', newline='') as file:
        writer = csv.writer(file)
        # Write the headers to the CSV
        writer.writerow(['Title', 'Link', 'Snippet'])

        # Iterate over the patents in the response and write them to the CSV
        try:
            for item in data.get("items", []):
                title = item.get('title', 'N/A')
                link = item.get('link', 'N/A')
                snippet = item.get('snippet', 'N/A')

                # Write the data to the CSV file
                writer.writerow([title, link, snippet])
        except TypeError:
            # Handle the case where my_variable is None
            print("my_variable is None")

    print("Data has been written to 'Anduril_patents.csv'.")
else:
    print(f"Failed to retrieve data: {response.status_code}")
    print(response.text)

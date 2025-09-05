import requests, json

def fetch_anduril_patents():
    url = "https://search.patentsview.org/api/v1/patent/"
    headers = {
        "X-Api-Key": "MyKey",  # replace with your API key
        "Content-Type": "application/json"
    }
    payload = {
        "q": {
            "_and": [
                {"_eq": {"assignees.assignee_organization": "IBM"}},
                {"_gte": {"patent_date": "2018-01-01"}},
                {"_lte": {"patent_date": "2025-12-31"}}
            ]
        },
        "f": ["patent_id", "patent_number", "patent_date", "patent_title"]
    }

    response = requests.post(url, headers=headers, json=payload)
    try:
        response.raise_for_status()
        return response.json()
    except requests.exceptions.HTTPError as err:
        print(f"HTTP Error: {err}, Response: {response.text}")
    except Exception as e:
        print(f"Error: {e}")

# --- Call the function and print results ---
data = fetch_anduril_patents()

if data and "patents" in data.get("results", {}):
    for patent in data["results"]["patents"]:
        print(f"Patent ID: {patent.get('patent_id')}")
        print(f"Patent Number: {patent.get('patent_number')}")
        print(f"Date: {patent.get('patent_date')}")
        print(f"Title: {patent.get('patent_title')}\n")
else:
    print("No patents found in the given timeframe.")

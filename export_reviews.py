import os
from apify_client import ApifyClient

def main():
    # Initialize the ApifyClient with your API token
    # Get your API token here: https://console.apify.com/account#/integrations
    token = os.getenv("APIFY_TOKEN")
    if not token:
        print("Error: APIFY_TOKEN environment variable is not set.")
        print("Get your token from: https://console.apify.com/account#/integrations")
        print("Run: export APIFY_TOKEN='your_token'")
        return

    client = ApifyClient(token)

    # Configure the scraper input
    run_input = {
        "domain": "apify.com",  # Replace with any domain (e.g. 'amazon.com')
        "maxPages": 3,
        "minRating": 1
    }

    print("Running Trustpilot Reviews Scraper on the Apify platform...")
    # Run the Actor and wait for it to finish
    run = client.actor("knobby_wallpaper/trustpilot-reviews-scraper").call(run_input=run_input)

    print(f"Actor run finished! Status: {run['status']}")
    print(f"Dataset ID: {run['defaultDatasetId']}")

    # Fetch results from the default dataset
    print("Fetching results...")
    dataset_items = client.dataset(run["defaultDatasetId"]).list_items().items

    print(f"\nSuccessfully extracted {len(dataset_items)} reviews:")
    for idx, item in enumerate(dataset_items[:5]):
        print(f"{idx+1}. [{item['rating']} / 5] {item['authorName']} - {item['title']}")

    # Direct CSV download link
    csv_url = f"https://api.apify.com/v2/datasets/{run['defaultDatasetId']}/items?format=csv&clean=1"
    print(f"\n📥 Direct CSV Download Link: {csv_url}")

if __name__ == "__main__":
    main()

import os
import json
from apify_client import ApifyClient


def scraper(value_received):
    token = os.environ.get("APIFY_API_TOKEN") or os.environ.get("APIFY_TOKEN")
    if not token or token.strip() == "":
        return (
            "Error: Apify API token not set. To scrape Google Maps:\n"
            "  1. Sign up at https://apify.com and open Settings → Integrations.\n"
            "  2. Copy your API token.\n"
            "  3. Set it before running: export APIFY_API_TOKEN='your-token-here'\n"
            "     (or on Windows: set APIFY_API_TOKEN=your-token-here)"
        )
    apify_client = ApifyClient(token)

    run_input = {
        "deeperCityScrape": False,
        "includeWebResults": False,
        "language": "en",
        "maxCrawledPlacesPerSearch": 50,
        "maxImages": 1,
        "maxQuestions": 0,
        "maxReviews": 0,
        "onlyDataFromSearchPage": False,
        "scrapeDirectories": False,
        "scrapeResponseFromOwnerText": True,
        "scrapeReviewId": True,
        "scrapeReviewUrl": True,
        "scrapeReviewerId": True,
        "scrapeReviewerName": True,
        "scrapeReviewerUrl": True,
        "skipClosedPlaces": False,
        "startUrls": [
            {
            "url": value_received,
            }
        ],
        "reviewsSort": "newest",
        "reviewsFilterString": "",
        "searchMatching": "all",
        "placeMinimumStars": "",
        "allPlacesNoSearchAction": ""
    }
    run = apify_client.actor("nwua9Gu5YrADL7ZDj").call(run_input=run_input)
    os.makedirs("datasets", exist_ok=True)
    for item in apify_client.dataset(run["defaultDatasetId"]).iterate_items():
       safe_title = item["title"].replace(" ", "")
       filename = os.path.join("datasets", safe_title + ".json")
       with open(filename, "w") as outfile:
          json.dump(item,outfile)
        #print(item)
       result = "Gatherd Data Saved in to" + filename +'\n'
    return result


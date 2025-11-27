import requests
from bs4 import BeautifulSoup
import os

def fetch_marketing_blogs():
    """
    Fetches marketing content from various blogs and saves it to a text file.
    """
    urls = [
        "https://buffer.com/library/social-media-marketing-strategy/",
        "https://blog.hubspot.com/marketing/marketing-strategies",
        "https://neilpatel.com/blog/online-marketing-strategies/",
        "https://www.wordstream.com/blog/ws/2022/04/19/digital-marketing-strategies",
        "https://moz.com/beginners-guide-to-seo",
        "https://www.searchenginejournal.com/seo-guide/",
        "https://contentmarketinginstitute.com/articles/",
        "https://copyblogger.com/content-marketing/",
        "https://ahrefs.com/blog/marketing-ideas/",
        "https://www.semrush.com/blog/digital-marketing-strategy/",
        "https://backlinko.com/content-marketing-this-year",
        "https://sproutsocial.com/insights/social-media-marketing-strategy/",
        "https://hootsuite.com/blog/social-media-marketing-strategy",
        "https://www.socialmediaexaminer.com/social-media-marketing-strategy-how-to-create-one/",
        "https://www.convinceandconvert.com/digital-marketing/digital-marketing-strategy/",
        "https://www.smartinsights.com/digital-marketing-strategy/",
        "https://marketingland.com/library/channel/social-media-marketing",
        "https://www.kaushik.net/avinash/digital-marketing-and-measurement-model/",
        "https://cxl.com/blog/growth-marketing/",
        "https://unbounce.com/landing-page-articles/"
    ]
    
    all_content = ""
    
    print("Fetching marketing blogs...")
    for url in urls:
        try:
            print(f"Scraping {url}...")
            headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'}
            response = requests.get(url, headers=headers, timeout=10)
            
            if response.status_code == 200:
                soup = BeautifulSoup(response.content, 'html.parser')
                
                # Extract title
                title = soup.title.string if soup.title else url
                all_content += f"\n\n# Source: {title} ({url})\n"
                
                # Extract main content (paragraphs and headers)
                # This is a generic extraction, might need tuning for specific sites
                for element in soup.find_all(['h1', 'h2', 'h3', 'p', 'li']):
                    text = element.get_text().strip()
                    if len(text) > 50: # Filter out short nav items
                        all_content += text + "\n"
            else:
                print(f"Failed to fetch {url}: Status {response.status_code}")
                
        except Exception as e:
            print(f"Error scraping {url}: {e}")

    # Save to file
    output_path = os.path.join("data", "marketing_knowledge.txt")
    
    # Ensure directory exists
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(all_content)
    
    print(f"Successfully saved blog content to {output_path}")

if __name__ == "__main__":
    fetch_marketing_blogs()

from fastapi import FastAPI, Query, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import PlainTextResponse
import requests
from bs4 import BeautifulSoup
import urllib.parse

app = FastAPI(title="Wikipedia Country Outline API")

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


def get_wikipedia_url(country: str) -> str:
    """Generate Wikipedia URL for a country."""
    base_url = "https://en.wikipedia.org/wiki/"
    encoded_country = urllib.parse.quote(country)
    return f"{base_url}{encoded_country}"


def fetch_wikipedia_page(url: str) -> str:
    """Fetch Wikipedia page HTML."""
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        return response.text
    except requests.RequestException as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch Wikipedia page: {str(e)}")


def extract_headings(html: str) -> list:
    """Extract all headings (H1-H6) from HTML."""
    soup = BeautifulSoup(html, 'html.parser')
    
    # Find the main content area (usually in #mw-content-text)
    content = soup.find('div', {'id': 'mw-content-text'})
    if not content:
        content = soup.find('body')
    
    headings = []
    for tag in content.find_all(['h1', 'h2', 'h3', 'h4', 'h5', 'h6']):
        # Skip navigation and other non-content headings
        if tag.get('class') and 'mw-heading' in ' '.join(tag.get('class', [])):
            continue
        
        text = tag.get_text(strip=True)
        level = int(tag.name[1])  # Extract number from h1, h2, etc.
        
        if text:  # Only add non-empty headings
            headings.append({'level': level, 'text': text})
    
    return headings


def generate_markdown_outline(headings: list, country_name: str) -> str:
    """Generate Markdown outline from headings."""
    lines = ["## Contents", ""]
    
    # Find the main title (usually first H1)
    main_title_found = False
    for heading in headings:
        if heading['level'] == 1 and not main_title_found:
            lines.append(f"# {heading['text']}")
            main_title_found = True
        else:
            # Add appropriate number of # based on level
            md_heading = "#" * (heading['level'] + 1)
            lines.append(f"{md_heading} {heading['text']}")
    
    return "\n".join(lines)


@app.get("/")
def root():
    """Root endpoint with API information."""
    return {
        "message": "Wikipedia Country Outline API",
        "usage": "GET /api/outline?country=CountryName",
        "example": "/api/outline?country=Vanuatu"
    }


@app.get("/api/outline", response_class=PlainTextResponse)
def get_outline(country: str = Query(..., description="Name of the country")):
    """
    Get Wikipedia outline for a country.
    
    Args:
        country: Name of the country
    
    Returns:
        Markdown-formatted outline with headings from Wikipedia
    """
    try:
        # Get Wikipedia URL
        wiki_url = get_wikipedia_url(country)
        
        # Fetch Wikipedia page
        html = fetch_wikipedia_page(wiki_url)
        
        # Extract headings
        headings = extract_headings(html)
        
        if not headings:
            raise HTTPException(status_code=404, detail="No headings found. The country may not exist or the page structure is unexpected.")
        
        # Generate Markdown outline
        outline = generate_markdown_outline(headings, country)
        
        return outline
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An error occurred: {str(e)}")


if __name__ == "__main__":
    import uuyicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)


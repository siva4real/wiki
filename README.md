# Wikipedia Country Outline API

A web application that extracts headings from Wikipedia country pages and generates a Markdown outline.

## Features

- Fetch Wikipedia pages for any country
- Extract all headings (H1-H6) maintaining hierarchy
- Generate Markdown-formatted outlines
- RESTful API with CORS support
- Deployed on Render

## API Usage

### Endpoint

```
GET /api/outline?country=<CountryName>
```

### Example

```
GET /api/outline?country=Vanuatu
```

### Response

The API returns a Markdown-formatted outline:

```markdown
## Contents

# Vanuatu

## Etymology

## History

### Prehistory
...
```

## Local Development

### Installation

1. Clone the repository
2. Install dependencies:

```bash
pip install -r requirements.txt
```

### Running the Application

```bash
python app.py
```

Or using uvicorn directly:

```bash
uvicorn app:app --host 0.0.0.0 --port 8000
```

The API will be available at `http://localhost:8000`

## Deployment on Render

1. Push your code to a Git repository (GitHub, GitLab, etc.)
2. Connect your repository to Render
3. Render will automatically detect the Python application
4. The API will be available at your Render URL

### Render Configuration

Render will automatically:
- Detect Python as the runtime
- Install dependencies from `requirements.txt`
- Start the application using uvicorn

## API Documentation

Interactive API documentation is available at:
- Swagger UI: `http://your-url/docs`
- ReDoc: `http://your-url/redoc`

## Dependencies

- FastAPI: Web framework
- Uvicorn: ASGI server
- BeautifulSoup4: HTML parsing
- Requests: HTTP client
- Lxml: XML/HTML parser

## License

MIT


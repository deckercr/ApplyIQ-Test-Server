# Adzuna API Tester - Flask Application

A Flask web application to test and interact with the Adzuna Job Search API.

## Features

- Job search with customizable parameters
- Support for multiple countries (US, UK, Canada, Australia, Germany, France)
- Location-based search
- Salary information display
- Beautiful, responsive UI
- Real-time job statistics

## Setup Instructions

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure API Credentials

Your API credentials are already configured in the `.env` file:
- Application ID: ecf66206
- Application Key: 64a122db478814b02d72041ff34219f4

### 3. Run the Application

```bash
python app.py
```

The application will start on `http://localhost:5000`

## Usage

### Web Interface

1. Open your browser and navigate to `http://localhost:5000`
2. Enter search criteria:
   - Job title or keywords
   - Country
   - Location (city)
   - Number of results per page
   - Page number
3. Click "Search Jobs" to see results

### API Endpoints

The application provides several API endpoints:

#### 1. Search Jobs
```
POST /search
Content-Type: application/json

{
    "query": "software engineer",
    "country": "us",
    "location": "New York",
    "results_per_page": 20,
    "page": 1
}
```

#### 2. Get Job Details
```
GET /job-details/<country>/<job_id>
```

#### 3. Get Top Companies
```
GET /top-companies/<country>
```

#### 4. Get Salary History
```
GET /history?country=us&location=New York&category=it-jobs
```

## API Response Format

The search endpoint returns:
```json
{
    "success": true,
    "data": {
        "results": [...],
        "count": 1234,
        "mean": 75000
    },
    "count": 1234,
    "mean_salary": 75000
}
```

## Adzuna API Documentation

For more information about the Adzuna API:
- Official Documentation: https://developer.adzuna.com/docs
- API Overview: https://developer.adzuna.com/overview

## Supported Countries

- `us` - United States
- `gb` - United Kingdom
- `ca` - Canada
- `au` - Australia
- `de` - Germany
- `fr` - France

## Testing the API

You can test different API features:

1. Basic job search
2. Location-specific searches
3. Country-specific searches
4. Pagination
5. Salary data
6. Top companies hiring

## Security Note

The `.env` file contains your API credentials. Make sure to:
- Never commit the `.env` file to version control
- Keep your API credentials secure
- Use environment variables in production

## Project Structure

```
applyiq/
├── app.py              # Main Flask application
├── templates/
│   └── index.html      # Web interface
├── .env                # API credentials (not in git)
├── requirements.txt    # Python dependencies
└── README.md          # This file
```

## Troubleshooting

If you encounter issues:

1. Check that all dependencies are installed
2. Verify your API credentials in the `.env` file
3. Ensure the Flask server is running on port 5000
4. Check the browser console for any JavaScript errors
5. Review the terminal output for server errors

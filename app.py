"""
ApplyIQ - Job Search Application

A Flask-based web application that interfaces with the Adzuna API to provide
job search functionality, company information, and salary history data.

This application provides endpoints for:
- Searching job listings
- Retrieving specific job details
- Finding top hiring companies
- Accessing salary history data
"""

from flask import Flask, render_template, request, jsonify
import requests
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Initialize Flask application
app = Flask(__name__)

# Adzuna API configuration
# These credentials are loaded from environment variables for security
APP_ID = os.getenv('ADZUNA_APP_ID')
APP_KEY = os.getenv('ADZUNA_APP_KEY')
BASE_URL = 'https://api.adzuna.com/v1/api/jobs'


@app.route('/')
def index():
    """
    Render the main landing page.

    Returns:
        str: Rendered HTML template for the index page
    """
    return render_template('index.html')


@app.route('/search', methods=['POST'])
def search_jobs():
    """
    Search for jobs using the Adzuna API.

    Accepts a JSON payload with search parameters and returns matching job listings
    along with metadata like result count and mean salary.

    Request JSON Parameters:
        query (str, optional): Job title or keywords to search for. Defaults to ''.
        country (str, optional): Country code (e.g., 'us', 'uk'). Defaults to 'us'.
        location (str, optional): Location/city to search in. Defaults to ''.
        results_per_page (int, optional): Number of results per page. Defaults to 10.
        page (int, optional): Page number for pagination. Defaults to 1.

    Returns:
        tuple: JSON response with success status, job data, count, and mean salary
               Status code 200 on success, 500 on error

    Example:
        POST /search
        {
            "query": "software engineer",
            "location": "San Francisco",
            "results_per_page": 20
        }
    """
    # Extract JSON data from the request body
    data = request.get_json()

    # Get search parameters with default values
    query = data.get('query', '')
    country = data.get('country', 'us')
    location = data.get('location', '')
    results_per_page = data.get('results_per_page', 10)
    page = data.get('page', 1)

    # Construct the Adzuna API endpoint URL
    url = f"{BASE_URL}/{country}/search/{page}"

    # Prepare query parameters for the API request
    params = {
        'app_id': APP_ID,
        'app_key': APP_KEY,
        'results_per_page': results_per_page,
        'what': query,  # Job title/keywords
        'where': location,  # Location filter
        'content-type': 'application/json'
    }

    try:
        # Make GET request to Adzuna API
        response = requests.get(url, params=params)
        response.raise_for_status()  # Raise exception for 4xx/5xx status codes
        results = response.json()

        # Return successful response with job data
        return jsonify({
            'success': True,
            'data': results,
            'count': results.get('count', 0),  # Total number of results
            'mean_salary': results.get('mean', 0)  # Average salary for results
        })
    except requests.exceptions.RequestException as e:
        # Handle any request errors (network, timeout, HTTP errors)
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/job-details/<country>/<job_id>')
def job_details(country, job_id):
    """
    Retrieve detailed information for a specific job listing.

    Args:
        country (str): Country code where the job is listed (e.g., 'us', 'uk')
        job_id (str): Unique identifier for the job advert

    Returns:
        tuple: JSON response containing job details
               Status code 200 on success, 500 on error

    Example:
        GET /job-details/us/12345678
    """
    # Construct URL for specific job advert
    url = f"{BASE_URL}/{country}/adverts/{job_id}"

    # API authentication parameters
    params = {
        'app_id': APP_ID,
        'app_key': APP_KEY
    }

    try:
        # Fetch job details from Adzuna API
        response = requests.get(url, params=params)
        response.raise_for_status()
        return jsonify({
            'success': True,
            'data': response.json()
        })
    except requests.exceptions.RequestException as e:
        # Return error response if request fails
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/top-companies/<country>')
def top_companies(country='us'):
    """
    Retrieve a list of top companies currently hiring in a specified country.

    Args:
        country (str, optional): Country code to get top companies for. Defaults to 'us'.

    Returns:
        tuple: JSON response with list of top hiring companies
               Status code 200 on success, 500 on error

    Example:
        GET /top-companies/uk
    """
    # Construct URL for top companies endpoint
    url = f"{BASE_URL}/{country}/top_companies"

    # API authentication parameters
    params = {
        'app_id': APP_ID,
        'app_key': APP_KEY
    }

    try:
        # Fetch top companies data from Adzuna API
        response = requests.get(url, params=params)
        response.raise_for_status()
        return jsonify({
            'success': True,
            'data': response.json()
        })
    except requests.exceptions.RequestException as e:
        # Return error response if request fails
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/history')
def salary_history():
    """
    Retrieve historical salary data for a specific location and job category.

    Query Parameters:
        country (str, optional): Country code. Defaults to 'us'.
        location (str, optional): Location/region to get salary history for. Defaults to ''.
        category (str, optional): Job category to filter by. Defaults to ''.

    Returns:
        tuple: JSON response with historical salary trends
               Status code 200 on success, 500 on error

    Example:
        GET /history?country=us&location=California&category=IT Jobs
    """
    # Extract query parameters from URL
    country = request.args.get('country', 'us')
    location = request.args.get('location', '')
    category = request.args.get('category', '')

    # Construct URL for salary history endpoint
    url = f"{BASE_URL}/{country}/history"

    # Prepare parameters including filters
    params = {
        'app_id': APP_ID,
        'app_key': APP_KEY,
        'location0': location,  # Primary location filter
        'category': category  # Job category filter
    }

    try:
        # Fetch salary history data from Adzuna API
        response = requests.get(url, params=params)
        response.raise_for_status()
        return jsonify({
            'success': True,
            'data': response.json()
        })
    except requests.exceptions.RequestException as e:
        # Return error response if request fails
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


if __name__ == '__main__':
    # Run the Flask development server
    # Debug mode enabled for development (provides detailed error pages and auto-reload)
    # Server runs on port 5000 by default
    app.run(debug=True, port=5000)

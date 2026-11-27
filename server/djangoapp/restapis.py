import logging
import os
import requests
from dotenv import load_dotenv

load_dotenv()

logger = logging.getLogger(__name__)

backend_url = os.getenv('backend_url', default="http://localhost:3030")
sentiment_analyzer_url = os.getenv(
    'sentiment_analyzer_url',
    default="http://localhost:5050/",
)


def get_request(endpoint, **kwargs):
    params = ""
    if kwargs:
        for key, value in kwargs.items():
            params = params + key + "=" + value + "&"
    request_url = backend_url.rstrip('/') + endpoint + "?" + params
    logger.debug("GET from %s", request_url)
    try:
        response = requests.get(request_url)
        return response.json()
    except Exception as err:
        logger.error("Network exception occurred: %s", err)


def analyze_review_sentiments(text):
    request_url = sentiment_analyzer_url.rstrip('/') + "/analyze/" + text
    try:
        response = requests.get(request_url)
        return response.json()
    except Exception as err:
        logger.error("Unexpected %r, %r", err, type(err))


def post_review(data_dict):
    request_url = backend_url.rstrip('/') + "/insert_review"
    try:
        response = requests.post(request_url, json=data_dict)
        return response.json()
    except Exception as err:
        logger.error("Network exception occurred: %s", err)

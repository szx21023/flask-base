import requests

from .const import DEFAULT_REQUEST_TIMEOUT
from ..base_exception import BadGatewayException, ExternalServiceErrorException

def request(method, url, **kwargs):
    """
    A wrapper around the requests library to handle HTTP requests.
    
    Args:
        method (str): The HTTP method to use (GET, POST, etc.).
        url (str): The URL to send the request to.
        **kwargs: Additional arguments to pass to the requests library.
    
    Returns:
        Response: The response object from the requests library.
    """
    try:
        response = requests.request(method, url, timeout=DEFAULT_REQUEST_TIMEOUT, **kwargs)
        response.raise_for_status()  # Raise an HTTPError for bad responses (4xx and 5xx)
    
    except requests.exceptions.HTTPError as e:
        message = f"method: {method}, url: {url}, data: {kwargs}, error: {e}"
        exception = ExternalServiceErrorException(message)
        raise exception
    
    except Exception as e:
        message = f"method: {method}, url: {url}, data: {kwargs}, error: {e}"
        exception = BadGatewayException(message)
        raise exception

    return response

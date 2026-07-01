"""Patrón de retry con backoff exponencial para llamadas HTTP."""
import time
import requests
from requests.exceptions import RequestException


RETRYABLE_STATUSES = {429, 500, 502, 503, 504}
DEFAULT_MAX_RETRIES = 4
DEFAULT_BASE_DELAY = 1.0


def fetch_with_retry(url, max_retries=DEFAULT_MAX_RETRIES, base_delay=DEFAULT_BASE_DELAY):
    """
    GET con retry + backoff exponencial.
    Reintenta ante timeouts, errores de conexión y status HTTP retryable.
    """
    for attempt in range(1, max_retries + 1):
        try:
            response = requests.get(url, timeout=10)
            if response.status_code in RETRYABLE_STATUSES:
                raise RequestException(f"Status retryable: {response.status_code}")
            response.raise_for_status()
            return response
        except RequestException as exc:
            if attempt == max_retries:
                raise
            delay = base_delay * (2 ** (attempt - 1))
            print(f"Intento {attempt}/{max_retries} fallido ({exc}). Reintentando en {delay}s...")
            time.sleep(delay)


# Uso:
# response = fetch_with_retry("https://api.example.com/data")

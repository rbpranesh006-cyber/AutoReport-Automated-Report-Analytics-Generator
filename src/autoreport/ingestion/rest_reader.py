import json
from urllib.error import HTTPError, URLError
from urllib.parse import urlparse
from urllib.request import Request, urlopen

import pandas as pd


def read_rest_api(
    url: str,
    timeout: int = 10,
) -> pd.DataFrame:
    """Fetch JSON records from a REST API and return a DataFrame."""
    parsed_url = urlparse(url)

    if parsed_url.scheme not in {"http", "https"} or not parsed_url.netloc:
        raise ValueError("A valid HTTP or HTTPS API URL is required.")

    if timeout <= 0:
        raise ValueError("Timeout must be greater than zero.")

    request = Request(
        url,
        headers={"Accept": "application/json"},
        method="GET",
    )

    try:
        with urlopen(request, timeout=timeout) as response:
            data = json.loads(response.read().decode("utf-8-sig"))

    except HTTPError as exc:
        raise ValueError(f"REST API returned HTTP error: {exc.code}") from exc
    except URLError as exc:
        raise ConnectionError(f"Unable to connect to REST API: {exc.reason}") from exc
    except (json.JSONDecodeError, UnicodeDecodeError) as exc:
        raise ValueError("REST API returned invalid JSON.") from exc

    if not isinstance(data, list):
        raise ValueError("REST API response must contain a list of objects.")

    if not all(isinstance(item, dict) for item in data):
        raise ValueError("Each API record must be a JSON object.")

    return pd.DataFrame(data)

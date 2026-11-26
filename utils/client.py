"""Small HTTPS client for the AdapterSpot label reader API (https://adapterspot.com/en/api/)."""

from typing import Any

import requests

BASE_URL = "https://api.adapterspot.com"

# Messages for the documented error codes; the API key is never echoed back.
ERRORS = {
    "bad_image": "The image could not be decoded. Send a JPEG, PNG or WebP photo.",
    "bad_request": "The request was not valid. Check the input values.",
    "unauthorized": "The API key is missing or invalid. Request a free key on the AdapterSpot API page.",
    "unreadable": "The label could not be read. Retake the photo closer and sharper, with the output side of the label in view.",
    "quota_exceeded": "The free label reads for this month are used up. Mail info@adapterspot.com for a larger quota.",
    "busy": "The label reader is temporarily at capacity. Try again in a few minutes.",
}


class AdapterSpotError(Exception):
    pass


def call(method: str, path: str, api_key: str, *, params: dict | None = None,
         json: dict | None = None, timeout: int = 20) -> dict[str, Any]:
    try:
        response = requests.request(
            method,
            BASE_URL + path,
            headers={"X-API-Key": api_key, "User-Agent": "dify-plugin-adapterspot/0.1.0"},
            params=params,
            json=json,
            timeout=timeout,
        )
    except requests.RequestException as exc:
        raise AdapterSpotError(f"Could not reach the AdapterSpot API: {type(exc).__name__}") from None
    try:
        data = response.json()
    except ValueError:
        data = {}
    if response.ok:
        return data
    code = data.get("error") if isinstance(data, dict) else None
    message = (data.get("message") if isinstance(data, dict) else None) or ERRORS.get(code)
    raise AdapterSpotError(message or f"AdapterSpot API error (HTTP {response.status_code}).")

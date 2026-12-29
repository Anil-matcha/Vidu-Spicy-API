"""Minimal client for the Vidu Spicy endpoints on the Muapi API."""
import os
import time

import requests

BASE = "https://api.muapi.ai/api/v1"


class ViduSpicyAPI:
    def __init__(self, api_key: str | None = None):
        self.api_key = api_key or os.environ["MUAPI_API_KEY"]

    def _headers(self):
        return {"x-api-key": self.api_key}

    def submit(self, endpoint: str, **payload) -> str:
        r = requests.post(f"{BASE}/{endpoint}", json=payload, headers=self._headers(), timeout=60)
        r.raise_for_status()
        return r.json()["request_id"]

    def wait(self, request_id: str, interval: int = 5, timeout: int = 1800) -> dict:
        deadline = time.time() + timeout
        while time.time() < deadline:
            r = requests.get(f"{BASE}/predictions/{request_id}/result", headers=self._headers(), timeout=60)
            data = r.json()
            data = data.get("detail", data)
            if data.get("status") == "completed":
                return data
            if data.get("status") == "failed":
                raise RuntimeError(data.get("error") or "generation failed")
            r.raise_for_status()
            time.sleep(interval)
        raise TimeoutError(request_id)

    def generate(self, endpoint: str, **payload) -> dict:
        return self.wait(self.submit(endpoint, **payload))

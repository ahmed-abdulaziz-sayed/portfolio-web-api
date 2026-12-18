"""Thin client for the restful-booker demo API."""

from typing import Any

import requests


class BookerClient:
    def __init__(self, base_url: str, timeout: int = 20) -> None:
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update({"Content-Type": "application/json", "Accept": "application/json"})

    def authenticate(self, username: str, password: str) -> requests.Response:
        response = self.session.post(
            f"{self.base_url}/auth",
            json={"username": username, "password": password},
            timeout=self.timeout,
        )
        if "token" in response.json():
            self.session.headers["Cookie"] = f"token={response.json()['token']}"
        return response

    def ping(self) -> requests.Response:
        return self.session.get(f"{self.base_url}/ping", timeout=self.timeout)

    def create(self, payload: dict) -> requests.Response:
        return self.session.post(f"{self.base_url}/booking", json=payload, timeout=self.timeout)

    def get(self, booking_id: int) -> requests.Response:
        return self.session.get(f"{self.base_url}/booking/{booking_id}", timeout=self.timeout)

    def update(self, booking_id: int, payload: dict) -> requests.Response:
        return self.session.put(f"{self.base_url}/booking/{booking_id}", json=payload, timeout=self.timeout)

    def delete(self, booking_id: int) -> requests.Response:
        return self.session.delete(f"{self.base_url}/booking/{booking_id}", timeout=self.timeout)

    def anonymous(self) -> requests.Session:
        """A session with no token, for the negative cases."""
        session = requests.Session()
        session.headers.update({"Content-Type": "application/json", "Accept": "application/json"})
        return session

    def raw_get(self, path: str, **params: Any) -> requests.Response:
        return self.session.get(f"{self.base_url}{path}", params=params, timeout=self.timeout)

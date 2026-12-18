"""Settings, read from environment variables with defaults for the public demo targets."""

import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    shop_url: str = os.getenv("SHOP_URL", "https://www.saucedemo.com")
    api_url: str = os.getenv("API_URL", "https://restful-booker.herokuapp.com")
    # Public demo credentials published on the service's own documentation page.
    api_user: str = os.getenv("API_USER", "admin")
    api_password: str = os.getenv("API_PASSWORD", "password123")
    timeout: int = int(os.getenv("TIMEOUT", "20"))
    headless: bool = os.getenv("HEADLESS", "1") == "1"

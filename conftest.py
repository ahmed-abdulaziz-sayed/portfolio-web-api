import pytest
from selenium import webdriver

from clients.booker_client import BookerClient
from config import Settings


@pytest.fixture(scope="session")
def settings() -> Settings:
    return Settings()


@pytest.fixture(scope="session")
def booker(settings: Settings) -> BookerClient:
    client = BookerClient(settings.api_url, settings.timeout)
    response = client.authenticate(settings.api_user, settings.api_password)
    assert "token" in response.json(), "could not authenticate against the booking service"
    return client


@pytest.fixture
def booking_payload() -> dict:
    return {
        "firstname": "Sample",
        "lastname": "Tester",
        "totalprice": 150,
        "depositpaid": True,
        "bookingdates": {"checkin": "2027-01-10", "checkout": "2027-01-12"},
        "additionalneeds": "Breakfast",
    }


@pytest.fixture
def booking(booker: BookerClient, booking_payload: dict):
    """Create a booking for one test and delete it afterwards."""
    created = booker.create(booking_payload)
    assert created.status_code == 200
    booking_id = created.json()["bookingid"]
    yield booking_id, booking_payload
    booker.delete(booking_id)


@pytest.fixture
def driver(settings: Settings):
    options = webdriver.ChromeOptions()
    if settings.headless:
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1400,900")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    # Stop Chrome's password-manager popups from swallowing clicks.
    options.add_experimental_option(
        "prefs",
        {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "profile.password_manager_leak_detection": False,
        },
    )
    drv = webdriver.Chrome(options=options)
    drv.implicitly_wait(0)  # explicit waits only
    yield drv
    drv.quit()

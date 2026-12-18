import pytest

from clients.booker_client import BookerClient


@pytest.mark.smoke
@pytest.mark.api
def test_service_is_up(booker: BookerClient):
    """The health endpoint answers 201 when the service is running."""
    assert booker.ping().status_code == 201

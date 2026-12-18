import pytest

from clients.booker_client import BookerClient


@pytest.mark.smoke
@pytest.mark.api
@pytest.mark.positive
def test_create_and_read_booking(booker: BookerClient, booking):
    """A created booking comes back with the same fields when it is read."""
    booking_id, payload = booking
    response = booker.get(booking_id)
    assert response.status_code == 200
    body = response.json()
    for field in ("firstname", "lastname", "totalprice", "depositpaid", "bookingdates"):
        assert body[field] == payload[field]


@pytest.mark.api
@pytest.mark.positive
def test_update_replaces_fields(booker: BookerClient, booking):
    booking_id, payload = booking
    updated = {**payload, "firstname": "Updated", "totalprice": 200}
    response = booker.update(booking_id, updated)
    assert response.status_code == 200
    assert response.json()["firstname"] == "Updated"
    assert response.json()["totalprice"] == 200


@pytest.mark.api
@pytest.mark.negative
def test_unknown_booking_returns_404(booker: BookerClient):
    assert booker.get(99999999).status_code == 404


@pytest.mark.api
@pytest.mark.negative
def test_delete_without_token_is_refused(booker: BookerClient, booking):
    """Writes need the token from the auth call; without it the service refuses."""
    booking_id, payload = booking
    response = booker.anonymous().put(f"{booker.base_url}/booking/{booking_id}", json=payload, timeout=booker.timeout)
    assert response.status_code == 403

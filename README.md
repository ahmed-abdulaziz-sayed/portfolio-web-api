# Web + API test framework (pytest, Selenium, requests)

[![tests](https://github.com/ahmed-abdulaziz-sayed/portfolio-web-api/actions/workflows/tests.yml/badge.svg)](https://github.com/ahmed-abdulaziz-sayed/portfolio-web-api/actions/workflows/tests.yml)

A small, working test project: four API tests against a public demo API and two browser tests against a public demo shop, run by pytest, with a GitHub Actions workflow that runs everything on every push.

It is a sample project. Both targets are public demos (the API is [restful-booker](https://restful-booker.herokuapp.com/apidoc/index.html), the shop is [saucedemo](https://www.saucedemo.com)), and the credentials used are the demo ones those sites publish. There is no employer, customer or production code or data in here.

## What the tests check (7 tests)

| Test | Type | What it proves |
| --- | --- | --- |
| `test_service_is_up` | API | the health endpoint answers 201 |
| `test_create_and_read_booking` | API | a created booking reads back with the same fields |
| `test_update_replaces_fields` | API | a full update (PUT) changes the fields it is given |
| `test_unknown_booking_returns_404` | API | a missing booking is a 404, not an error page |
| `test_delete_without_token_is_refused` | API | writes need the auth token; without it the service answers 403 |
| `test_valid_user_sees_products` | UI | a valid login reaches the product list |
| `test_locked_out_user_is_refused` | UI | a locked-out account is refused with the error message |

Markers: `smoke`, `api`, `ui`, `positive`, `negative`. For example `pytest -m api` runs only the API tests.

## How it is put together

```
config.py              settings from environment variables, with defaults for the demo sites
conftest.py            fixtures: authenticated API client, a booking that deletes itself, the browser
clients/booker_client.py  the API client: one method per endpoint, returns the response
tests/api/             API tests (health, CRUD, negative cases)
tests/ui/              browser tests with Selenium and explicit waits
pytest.ini             markers, and the HTML report
.github/workflows/     CI: installs dependencies, runs the suite, uploads the report
```

Two design points worth knowing:

- The API tests never leave data behind. The `booking` fixture creates a booking, gives it to the test, and deletes it afterwards.
- The UI tests wait on real conditions (`WebDriverWait`), not `sleep`. Each test starts from a fresh browser and logs in on its own, so tests do not depend on each other.

## Run it

Needs Python 3.10+ and Google Chrome (Selenium Manager fetches the matching driver).

```bash
python3 -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt

pytest            # everything
pytest -m api     # API only
pytest -m ui      # browser only
HEADLESS=0 pytest -m ui   # watch the browser
```

The run writes `reports/report.html`, a self-contained HTML report.

## CI

`.github/workflows/tests.yml` runs the whole suite on every push and pull request, then uploads `reports/` as a build artifact, so a failed run can be inspected without rerunning it locally.

## Notes

- The two demo services are shared public sandboxes, so an occasional slow response is possible. Timeouts are configurable with `TIMEOUT`.
- Nothing here is ordered, booked or paid for; the tests create and delete their own demo records only.

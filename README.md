# Sprint_6

UI test automation for the **Яндекс.Самокат** scooter rental service using Selenium WebDriver, pytest, and the Page Object Model (POM).

## Tech Stack

- **Python 3** — test scripting
- **Selenium WebDriver** — browser automation (Chrome, headless)
- **pytest** — test runner
- **Allure** — test reporting
- **Page Object Model** — page abstraction in `pages/`

## Project Structure

```
├── conftest.py                     # pytest fixtures (ChromeDriver setup/teardown)
├── data/
│   ├── __init__.py
│   ├── links.py                    # URL constants (BASE_URL, YA_URL)
│   └── static.py                   # test data (FAQs, order params, user agent)
├── locators/
│   ├── __init__.py
│   ├── locators_base_page.py       # cookie consent button locator
│   ├── locators_main_page.py       # main page element locators
│   └── locators_order_page.py      # order form element locators
├── pages/
│   ├── __init__.py
│   ├── base_page.py                # BasePage — common Selenium methods
│   ├── main_page.py                # MainPageScooter — homepage interactions
│   └── order_page.py               # OrderPage — order form interactions
├── tests/
│   ├── __init__.py
│   ├── test_main_page_elements.py  # FAQ accordion tests
│   └── test_order_scooter.py       # Order flow tests (5 atomic scenarios)
├── requirements.txt
└── README.md
```

## Setup

### 1. Create virtual environment and install dependencies

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 2. ChromeDriver

The tests use Chrome in headless mode. Ensure `chromedriver` is available on your `PATH` or use a driver manager like `webdriver-manager`.

## Running Tests

Run all tests:

```bash
pytest tests/
```

Run FAQ tests only:

```bash
pytest tests/test_main_page_elements.py
```

Run order flow tests only:

```bash
pytest tests/test_order_scooter.py
```

Run with verbose output:

```bash
pytest tests/ -v
```

## Allure Reports

Run tests with Allure results generation:

```bash
pytest tests/ --alluredir=allure_results
```

Clean previous results before a fresh run:

```bash
rm -rf allure_results && pytest tests/ --alluredir=allure_results
```

View the report in browser:

```bash
allure serve allure_results
```

Open a previously generated report as static HTML:

```bash
allure generate allure_results --clean && allure open
```

## Test Coverage

### FAQ Accordion (`test_main_page_elements.py`)

- Parameterized test covering **all 8 FAQ questions**
- Scrolls to the FAQ block, clicks each question, and asserts the answer text matches the expected value

### Order Flow (`test_order_scooter.py`)

5 atomic tests, each verifying a single behavior:

| # | Test | What it checks |
|---|------|----------------|
| 1 | `test_open_order_form_top` | Top «Заказать» button opens order page (`/order`) |
| 2 | `test_open_order_form_bottom` | Bottom «Заказать» button opens order page (`/order`) |
| 3 | `test_successful_order` | Filling the form and confirming shows «Заказ оформлен» |
| 4 | `test_scooter_logo_after_order` | Scooter logo redirects to `BASE_URL` after an order |
| 5 | `test_yandex_logo_after_order` | Yandex logo opens `ya.ru` in a new tab after an order |

Tests 1–2 verify entry points, test 3 is parametrized with 2 customer profiles. Tests 4–5 reuse the order placement flow via `_complete_order()` helper and assert only the logo behavior.

## Configuration

| Constant  | Value                                         |
|-----------|-----------------------------------------------|
| `BASE_URL`| `https://qa-scooter.education-services.ru/`  |
| `YA_URL`  | `https://ya.ru/`                              |

Browser options (headless, no-sandbox, 1920×1080) are configured in `conftest.py`.

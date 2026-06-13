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
├── conftest.py              # pytest fixtures (ChromeDriver setup/teardown)
├── data/
│   ├── __init__.py
│   └── links.py             # URL constants (BASE_URL, YA_URL)
├── pages/
│   ├── __init__.py
│   ├── main_page.py         # MainPageScooter — homepage interactions
│   └── order_page.py        # OrderPage — order form interactions
├── tests/
│   ├── __init__.py
│   ├── test_main_page_elements.py  # FAQ accordion tests
│   └── test_order_scooter.py       # Full order flow tests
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

## Allure Reports

Generate Allure results:

```bash
pytest --alluredir=allure_results
```

View the report:

```bash
allure serve allure_results
```

Existing report data is already stored in `allure_results/`.

## Test Coverage

### FAQ Accordion (`test_main_page_elements.py`)

- Parameterized test covering **all 8 FAQ questions**
- Scrolls to the FAQ block, clicks each question, and asserts the answer text matches the expected value

### Order Flow (`test_order_scooter.py`)

- **2 entry points**: top header button and bottom CTA button
- **2 data sets**: different customer profiles and rental options
- Full lifecycle per test:
  1. Open homepage → accept cookies
  2. Click "Заказать" (top or bottom)
  3. Fill Step 1 (name, surname, address, metro, phone)
  4. Fill Step 2 (date, rental period, color, comment)
  5. Confirm order
  6. Assert success modal text
  7. Verify scooter logo navigates back to homepage
  8. Verify Yandex logo opens `ya.ru` in a new tab

## Configuration

| Constant  | Value                                         |
|-----------|-----------------------------------------------|
| `BASE_URL`| `https://qa-scooter.education-services.ru/`  |
| `YA_URL`  | `https://ya.ru/`                              |

Browser options (headless, no-sandbox, 1920×1080) are configured in `conftest.py`.

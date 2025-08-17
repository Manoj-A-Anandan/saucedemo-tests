# SauceDemo Automated Testing Suite

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Selenium](https://img.shields.io/badge/Selenium-WebDriver-green.svg)](https://selenium-python.readthedocs.io/)
[![Pytest](https://img.shields.io/badge/Framework-Pytest-orange.svg)](https://docs.pytest.org/)
[![Allure](https://img.shields.io/badge/Reports-Allure-yellow.svg)](https://docs.qameta.io/allure/)

This repository contains a Python Selenium + Pytest automation test suite for SauceDemo.
It follows the Page Object Model (POM) design for better scalability and maintainability.
I also integrated Allure Reports for beautiful browser-based reporting.

## 📂 Project Structure

```
saucedemo-tests/
│── conftest.py               # Global pytest config (browser setup)
│── requirements.txt           # Python dependencies
│── README.md                  # Project documentation
│
├── pages/                     # Page Objects
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
│
├── tests/                     # Test cases
│   ├── test_login.py
│   ├── test_inventory.py
│   ├── test_cart.py
│   ├── test_checkout.py
│   └── test_ui_validations.py
│
└── reports/                   # Test reports (generated after runs)
    └── allure-results/
```

## 🚀 Setup Instructions

### 1. Clone the Repository
```bash
git clone https://github.com/<your-username>/saucedemo-tests.git
cd saucedemo-tests
```

### 2. Create & Activate Virtual Environment (recommended)
```bash
python -m venv venv
.\venv\Scripts\activate   # Windows
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run Tests

Run all tests:
```bash
python -m pytest -v 
```

Run with Allure results:
```bash
python -m pytest --alluredir=reports/allure-results
```

### 5. Generate & View Allure Reports
```bash
allure serve reports/allure-results
```

This will open a browser-based test report with detailed results, steps, and execution trends.

## Why This Test Suite is Well-Designed?

**Page Object Model (POM)** → Separates UI locators & actions from test logic.
- Easier to maintain (update only page files if UI changes).
- Cleaner, more readable test cases.

**Pytest Framework** → Simple, scalable, parameterized test execution.

**Allure Reports** → Provides interactive, professional test reports with step logs, screenshots, and charts.

**Comprehensive Test Coverage:**
- Login (valid & invalid users)
- Inventory (items visible, sorting options)
- Cart (add/remove products)
- Checkout (full flow to order completion)
- UI validations (logo, placeholders, etc.)

**Reusable Utilities** → Fixtures in conftest.py, helper methods in pages/ improve consistency.

**Cross-browser Ready** → Can easily extend to Firefox, Edge by updating fixture.

## 👨‍💻 Author

Developed by Manoj A for demonstrating structured UI test automation with modern Python tools.

## 🔗 Useful Links

- [SauceDemo Website](https://www.saucedemo.com/)
- [Selenium Documentation](https://selenium-python.readthedocs.io/)
- [Pytest Documentation](https://docs.pytest.org/)
- [Allure Framework](https://docs.qameta.io/allure/)

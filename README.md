# Smartwatch Pairing Test Automation

A Python-based test automation project using Pytest to test different smartwatch pairing scenarios.

## Test Scenarios

1. Successful smartwatch pairing.
2. Bluetooth turned off.
3. Watch out of Bluetooth range.
4. App closed during pairing.
5. Retry after pairing failure.
6. Different pairing outcomes.

## Tech Stack

- Python
- Pytest
- GitHub Actions
- Automated Testing
- AI-assisted Test Analysis

## Run Tests Locally

Install dependencies:

pip install -r requirements.txt

Run the tests:

pytest -v

## CI/CD

GitHub Actions is configured to run tests automatically whenever code is pushed or a pull request is created.

Test reports are uploaded as workflow artifacts.

## Note

This project currently tests simulated pairing logic. Real smartwatch hardware testing can be added using Appium and physical Android devices.

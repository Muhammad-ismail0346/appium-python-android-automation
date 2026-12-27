# Appium Android Automation Testing Project

## Project Overview
This project demonstrates Android mobile application automation testing using Appium, Python, and Pytest.

The project uses the sample ApiDemos Android application to automate basic UI interactions and validate application screens.

## Technologies & Tools
- Python 3.13
- Appium 3.9.1
- Appium Python Client
- Selenium
- Pytest
- Pytest HTML Report
- Android Emulator
- UiAutomator2
- Android Studio

## Test Scenarios

### Test Case 1: Accessibility Category
- Launch ApiDemos application.
- Locate the Accessibility category.
- Click the category.
- Verify that the Accessibility screen opens.

### Test Case 2: Bouncing Balls
- Launch ApiDemos application.
- Navigate to the Animation category.
- Select Bouncing Balls.
- Verify that the Bouncing Balls screen opens.

## Project Structure

```text
Appium_Python_Project/
│
├── test_api_demos.py
├── test_appium.py
├── report.html
└── README.md
```

## How to Run Tests

Install dependencies:

```bash
pip install Appium-Python-Client pytest pytest-html
```

Run tests:

```bash
pytest -v test_api_demos.py
```

Generate HTML report:

```bash
pytest -v test_api_demos.py --html=report.html --self-contained-html
```

## Test Results

- Total Test Cases: 2
- Passed: 2
- Failed: 0

## Author
Muhammad Ismail
SQA Engineer | QA Automation Engineer
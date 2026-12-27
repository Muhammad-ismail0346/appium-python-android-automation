import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options
import time


@pytest.fixture
def driver():
    options = UiAutomator2Options()
    options.platform_name = "Android"
    options.automation_name = "UiAutomator2"
    options.device_name = "Medium_Phone_API_37.0"
    options.udid = "emulator-5554"
    options.app_package = "io.appium.android.apis"
    options.app_activity = "io.appium.android.apis.ApiDemos"

    app_driver = webdriver.Remote(
        "http://127.0.0.1:4723",
        options=options
    )

    yield app_driver
    app_driver.quit()


def test_accessibility_category(driver):
    time.sleep(3)

    accessibility = driver.find_element(
        "xpath",
        '//android.widget.TextView[@text="Access\'ibility"]'
    )
    accessibility.click()

    time.sleep(2)

    assert "Accessibility" in driver.page_source


def test_bouncing_balls(driver):
    time.sleep(3)

    animation = driver.find_element(
        "xpath",
        '//android.widget.TextView[@text="Animation"]'
    )
    animation.click()

    time.sleep(2)

    bouncing_balls = driver.find_element(
        "xpath",
        '//android.widget.TextView[@text="Bouncing Balls"]'
    )
    bouncing_balls.click()

    time.sleep(2)

    assert "Bouncing Balls" in driver.page_source
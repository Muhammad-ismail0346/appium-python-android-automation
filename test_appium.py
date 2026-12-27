from appium import webdriver
from appium.options.android import UiAutomator2Options
import time

options = UiAutomator2Options()
options.platform_name = "Android"
options.automation_name = "UiAutomator2"
options.device_name = "Medium_Phone_API_37.0"
options.udid = "emulator-5554"

driver = webdriver.Remote(
    "http://127.0.0.1:4723",
    options=options
)

print("Appium connected successfully!")

# Open ApiDemos main screen
driver.terminate_app("io.appium.android.apis")
driver.activate_app("io.appium.android.apis")
time.sleep(3)


# Test Case 1: Accessibility
accessibility = driver.find_element(
    "xpath",
    '//android.widget.TextView[@text="Access\'ibility"]'
)

accessibility.click()
time.sleep(2)

assert "Accessibility" in driver.page_source

print("TEST 1 PASSED: Accessibility opened successfully!")

# Return to Categories
driver.back()
time.sleep(2)

# Test Case 2: Animation
animation = driver.find_element(
    "xpath",
    "//android.widget.TextView[@text='Animation']"
)

animation.click()
time.sleep(2)

# Click Bouncing Balls
bouncing_balls = driver.find_element(
    "xpath",
    "//android.widget.TextView[@text='Bouncing Balls']"
)

bouncing_balls.click()
time.sleep(2)

assert "Bouncing Balls" in driver.page_source

print("TEST 2 PASSED: Bouncing Balls opened successfully!")

driver.quit()
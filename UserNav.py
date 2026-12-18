
import os
from datetime import datetime

from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Website URLs
HOME_URL = "https://the-internet.herokuapp.com/"
LOGIN_URL = "https://the-internet.herokuapp.com/login"
CHECKBOX_URL = "https://the-internet.herokuapp.com/checkboxes"

# Create Chrome browser
driver = webdriver.Chrome()

# Wait object
wait = WebDriverWait(driver, 10)

# Clear old log when starting a new run
open("journey.log", "w").close()


# Function to verify URL and save log
def verify_and_log(step, expected_url):
    wait.until(EC.url_to_be(expected_url))

    actual_url = driver.current_url

    # Verify expected URL
    assert actual_url == expected_url, (
        f"URL mismatch! Expected: {expected_url}, Got: {actual_url}"
    )

    # Get current page title
    page_title = driver.title

    # Create timestamp
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Append details to log file
    with open("journey.log", "a", encoding="utf-8") as file:
        file.write(
            f"{timestamp} | {step} | {actual_url} | {page_title}\n"
        )

    print(f"{step}: PASS")


try:
    # Step 1: Open Home page
    driver.get(HOME_URL)
    verify_and_log("Home page", HOME_URL)

    # Step 2: Open Login page
    driver.get(LOGIN_URL)
    verify_and_log("Login page", LOGIN_URL)

    # Step 3: Open Checkboxes page
    driver.get(CHECKBOX_URL)
    verify_and_log("Checkboxes page", CHECKBOX_URL)

    # Step 4: Go Back to Login page
    driver.back()
    verify_and_log("Back to Login", LOGIN_URL)

    # Step 5: Go Back to Home page
    driver.back()
    verify_and_log("Back to Home", HOME_URL)

    # Step 6: Go Forward to Login page
    driver.forward()
    verify_and_log("Forward to Login", LOGIN_URL)

    # Step 7: Refresh Login page
    driver.refresh()
    verify_and_log("Refresh Login", LOGIN_URL)

    print("\nAll navigation steps passed!")

finally:
    driver.quit()

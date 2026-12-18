
import json  #module to read thr configure file
import os
import time
import struct #measures

from selenium import webdriver #control the browser
from selenium.webdriver.chrome.service import Service


# -----------------------------------
# 1. Load configuration
# -----------------------------------

with open("config1.json", "r") as file: # means read mode 
    config = json.load(file)

headless = config["headless"]

os.makedirs("screenshots", exist_ok=True)


# -----------------------------------
# 2. Create Chrome driver function
# -----------------------------------

def get_driver(headless=True, strategy="normal", log_file=None):

    options = webdriver.ChromeOptions()

    # Configure headless mode
    if headless:
        options.add_argument("--headless=new")
        options.add_argument("--window-size=1920,1080")

    # Configure page loading strategy
    options.page_load_strategy = strategy

    service = Service(   #service is responsible for starting and managing the chromriver process
        log_output=log_file,
        service_args=["--verbose"]  # It enable the detailed logging
    )

    return webdriver.Chrome(
        service=service,
        options=options
    )


# -----------------------------------
# 3. Test headless browser
# -----------------------------------

with open("driver.log", "a", encoding="utf-8") as log_file: #a means append mode 
                 # a mode  add the new information at the end of existing file without deleting the previous content

    driver = None

    try:
        print("\nTesting headless Chrome...")

        driver = get_driver(
            headless=headless,
            strategy="normal",
            log_file=log_file
        )

        driver.get("https://the-internet.herokuapp.com/")

        assert driver.title == "The Internet" #verify the actual page title matched with our expected title

        print("Page title:", driver.title)
        print("Browser version:",
              driver.capabilities["browserVersion"])

        # Save screenshot
        screenshot_path = "screenshots/headless_home.png"

        driver.save_screenshot(screenshot_path)

        print("Screenshot saved:", screenshot_path)

        # Read PNG dimensions without installing Pillow
        with open(screenshot_path, "rb") as image_file: #rb means read binary mode 
            image_file.seek(16)
            width, height = struct.unpack(">II", image_file.read(8))

        print("Screenshot width:", width)
        print("Screenshot height:", height)

        assert width == 1920, "Screenshot width is not 1920!"

        print("Headless test: PASS")

    except Exception as error:
        print("Headless test: FAIL", error)

    finally:
        if driver:
            driver.quit()


# -----------------------------------
# 4. Compare page load strategies
# -----------------------------------

url = "https://books.toscrape.com/"

strategies = ["normal", "eager"]  # It use list because we have to test with two different strategies

results = []

with open("driver.log", "a", encoding="utf-8") as log_file:

    for strategy in strategies:

        driver = None

        try:
            print(f"\nTesting strategy: {strategy}")

            driver = get_driver(
                headless=headless,
                strategy=strategy,
                log_file=log_file
            )

            # Start timer
            start_time = time.perf_counter()  #Python function is used to meeasur thee elapsed time accurately

            # Open website
            driver.get(url)

            # Stop timer
            end_time = time.perf_counter()

            load_time = end_time - start_time

            print("Page title:", driver.title)
            print("Loading time:", round(load_time, 3), "seconds")

            results.append((strategy, round(load_time, 3), "PASS"))

        except Exception as error:

            print(f"{strategy}: FAIL - {error}")

            results.append((strategy, 0, "FAIL"))

        finally:

            if driver:
                driver.quit()


# -----------------------------------
# 5. Print final summary
# -----------------------------------

print("\n========== PAGE LOAD SUMMARY ==========")

print(f"{'Strategy':<15}{'Time (seconds)':<20}{'Result'}")

for strategy, load_time, status in results:

    print(f"{strategy:<15}{load_time:<20}{status}")

print("=======================================")

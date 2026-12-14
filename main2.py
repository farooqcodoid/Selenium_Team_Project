
import json #read the configure file
import os # craete the screenshot folder
from datetime import datetime #generate cureeent date and time

from selenium import webdriver #open browser using selinium

# --------------------------------
# 1. Load browser configuration
# --------------------------------

with open("config.json", "r") as file: #r means read mode
    config = json.load(file) #read the json data and convert into python code 

browsers = config["browsers"]

# Create screenshots folder
os.makedirs("screenshots", exist_ok=True)


# --------------------------------
# 2. Create browser driver function
# --------------------------------

def get_driver(name):

    if name == "chrome":
        return webdriver.Chrome()

    elif name == "firefox":
        return webdriver.Firefox()

    elif name == "edge":
        return webdriver.Edge()

    else:
        raise ValueError(f"Unsupported browser: {name}")


# --------------------------------
# 3. Test each browser
# --------------------------------

results = []

for browser in browsers: # this loop has chrome,firefox,edge

    driver = None
    version = "N/A"

    try:
        print(f"\nTesting browser: {browser}")

        # Launch selected browser
        driver = get_driver(browser)

        # Open website
        driver.get("https://the-internet.herokuapp.com/")

        # Get browser version
        version = driver.capabilities["browserVersion"]

        print("Browser version:", version)  #i get browser version here

        # Take screenshot with timestamp
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S") #it generate the current date and time

        screenshot_name = f"screenshots/{browser}_{timestamp}.png"

        driver.save_screenshot(screenshot_name)

        print("Screenshot saved:", screenshot_name)

        # Verify page title
        assert driver.title == "The Internet", (
            f"Expected 'The Internet', but got '{driver.title}'"
        )

        print(f"{browser}: PASS")

        results.append((browser, version, "PASS"))

    except ValueError as error:

        print("ERROR:", error)

        results.append((browser, version, "FAIL"))

    except Exception as error:

        print(f"{browser}: FAIL - {error}")

        results.append((browser, version, "FAIL"))

    finally:

        if driver:
            driver.quit()


# --------------------------------
# 4. Print final summary
# --------------------------------

print("\n========== TEST SUMMARY ==========")

print(f"{'Browser':<15}{'Version':<20}{'Result'}")

for browser, version, status in results:

    print(f"{browser:<15}{version:<20}{status}")

print("==================================")

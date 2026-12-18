#how to open the multiple browser tabs,switch between tabs

from selenium import webdriver

driver = None #intialize driver variable

try:
    # Step 1: Open Chrome
    driver = webdriver.Chrome()

    # Open SauceDemo
    driver.get("https://www.saucedemo.com/")
    print("SauceDemo opened")

    # Save the first tab handle
    first_tab = driver.current_window_handle

    # Step 2: Open a new tab
    driver.switch_to.new_window("tab")
    driver.get("https://books.toscrape.com/")
    print("Books to Scrape opened in new tab")

    # Step 3: Check that 2 tabs are open
    assert len(driver.window_handles) == 2
    print("Two tabs check: PASS")

    # Step 4: Close the Books tab
    driver.close()
    print("Books tab closed")

    # Step 5: Switch back to SauceDemo
    driver.switch_to.window(first_tab)

    # Check that only 1 tab remains
    assert len(driver.window_handles) == 1
    print("One tab check: PASS")

    # Step 6: Intentional failure for testing exception handling
    assert 1 == 2, "This is an intentional test failure"

except Exception as error:
    print("Test failed:", error)

finally:
    # Step 7: Always close the complete browser
    if driver:
        driver.quit()
        print("Browser closed using quit()")

# Step 8: Access browser after quit
try:
    print(driver.title)

except Exception as error:
    print("Exception after quit:", type(error).__name__)

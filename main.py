
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Open Chrome browser
driver = webdriver.Chrome()

try:
    # Open Books to Scrape website
    driver.get("https://books.toscrape.com/")

    # Wait until the page title is available
    WebDriverWait(driver, 10).until(
        EC.title_contains("Books to Scrape")
    )

    print("Website opened successfully!")
    print("Page Title:", driver.title)

    # Find the book elements
    books = driver.find_elements(By.CSS_SELECTOR, "article.product_pod")

    print("Total books displayed:", len(books))

finally:
    driver.quit()

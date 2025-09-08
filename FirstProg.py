from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager

import time

chrome_options = webdriver.ChromeOptions()
#chrome_options.add_argument("--headless")  # Run in headless mode
chrome_options.add_argument("--no-sandbox")
chrome_options.add_argument("--disable-dev-shm-usage")

driver  = webdriver.Chrome(chrome_options)
driver.maximize_window()
# Navigate to the URL

driver.get("https://www.google.com")

# Print the title of the page
print("Page title is:", driver.title)

        # Find an element by its ID and print its text
        #element = driver.find_element(By.ID, "example-id")
        #print(element.text)

driver.quit()
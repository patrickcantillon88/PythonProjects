from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

def simple_selenium_example():
    # Setup Chrome driver (make sure chromedriver is installed)
    driver = webdriver.Chrome()
    
    try:
        # Navigate to Google
        driver.get("https://www.google.com")
        print("Opened Google")
        
        # Find the search box and search for something
        search_box = driver.find_element(By.NAME, "q")
        search_box.send_keys("Python programming")
        search_box.send_keys(Keys.RETURN)
        print("Searched for 'Python programming'")
        
        # Wait for results to load and get the first few result titles
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "h3"))
        )
        
        # Get search results
        results = driver.find_elements(By.CSS_SELECTOR, "h3")[:5]
        
        print("\nFirst 5 search results:")
        for i, result in enumerate(results, 1):
            print(f"{i}. {result.text}")
        
        time.sleep(2)  # Brief pause to see the results
        
    except Exception as e:
        print(f"An error occurred: {e}")
    
    finally:
        # Always close the browser
        driver.quit()
        print("\nBrowser closed")

if __name__ == "__main__":
    simple_selenium_example()
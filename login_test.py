from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# -----------------------------
# Test Case 1: Valid Login
# -----------------------------
def test_valid_login():
    driver = webdriver.Chrome()
    driver.get("https://the-internet.herokuapp.com/login")
    driver.maximize_window()

    driver.find_element(By.ID, "username").send_keys("tomsmith")
    driver.find_element(By.ID, "password").send_keys("SuperSecretPassword!")
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

    time.sleep(2)

    message = driver.find_element(By.ID, "flash").text
    if "You logged into a secure area!" in message:
        print("TC01 - Valid Login: PASS")
    else:
        print("TC01 - Valid Login: FAIL")

    driver.quit()

# -----------------------------
# Test Case 2: Invalid Login
# -----------------------------
def test_invalid_login():
    driver = webdriver.Chrome()
    driver.get("https://the-internet.herokuapp.com/login")
    driver.maximize_window()

    driver.find_element(By.ID, "username").send_keys("wronguser")
    driver.find_element(By.ID, "password").send_keys("wrongpass")
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

    time.sleep(2)

    message = driver.find_element(By.ID, "flash").text
    if "Your username is invalid!" in message:
        print("TC02 - Invalid Login: PASS")
    else:
        print("TC02 - Invalid Login: FAIL")

    driver.quit()

# -----------------------------
# Execute Tests
# -----------------------------
test_valid_login()
test_invalid_login()

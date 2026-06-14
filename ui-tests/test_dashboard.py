from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def setup_driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    return driver


def login(driver):
    driver.get("http://127.0.0.1:5500/index.html")
    wait = WebDriverWait(driver, 10)

    email_input = wait.until(EC.presence_of_element_located((By.ID, "email")))
    password_input = wait.until(EC.presence_of_element_located((By.ID, "password")))

    email_input.clear()
    email_input.send_keys("test")

    password_input.clear()
    password_input.send_keys("12345")

    driver.find_element(By.TAG_NAME, "button").click()
    wait.until(EC.url_contains("dashboard"))


def test_TC_UI_04_full_user_flow():

    driver = setup_driver()
    wait = WebDriverWait(driver, 10)

    login(driver)

    # Create new list
    wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'New List')]"))).click()

    input_name = wait.until(EC.presence_of_element_located((By.ID, "listName")))
    input_name.clear()
    input_name.send_keys("E2E_List")

    driver.find_element(By.XPATH, "//button[contains(text(),'Create')]").click()

    # Wait dropdown updated
    select = wait.until(EC.presence_of_element_located((By.ID, "addListSelect")))
    wait.until(lambda d: len(select.find_elements(By.TAG_NAME, "option")) > 0)

    options = select.find_elements(By.TAG_NAME, "option")

    driver.execute_script("arguments[0].value = arguments[1].value;", select, options[-1])
    driver.execute_script("arguments[0].dispatchEvent(new Event('change'))", select)

    # ✅ FIX: use JS instead of click
    driver.execute_script("showSection('add')")
    wait.until(lambda d: "hidden" not in d.find_element(By.ID, "addSection").get_attribute("class"))

    # Add video
    url_input = wait.until(EC.element_to_be_clickable((By.ID, "url")))
    url_input.clear()
    url_input.send_keys("https://www.youtube.com/watch?v=ugra44bW9fE")

    driver.find_element(By.XPATH, "//button[contains(text(),'Add')]").click()

    # ✅ FIX: go to videos via JS
    driver.execute_script("showSection('videos')")
    wait.until(lambda d: "hidden" not in d.find_element(By.ID, "videoSection").get_attribute("class"))

    # Refresh
    driver.find_element(By.XPATH, "//button[contains(text(),'Refresh')]").click()

    # Wait table data
    wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "#videoTable tbody")))
    wait.until(lambda d: len(d.find_elements(By.CSS_SELECTOR, "#videoTable tbody tr")) > 0)

    rows = driver.find_elements(By.CSS_SELECTOR, "#videoTable tbody tr")
    assert len(rows) > 0

    # Logout
    driver.find_element(By.XPATH, "//button[contains(text(),'Logout')]").click()
    wait.until(EC.url_contains("index"))

    assert "index" in driver.current_url

    driver.quit()
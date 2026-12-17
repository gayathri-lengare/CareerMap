from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC

def test_dashboard_recommendation_flow():
    driver = webdriver.Chrome()
    try:
        driver.get("http://127.0.0.1:5000")
        assert "CareerMap" in driver.title

        # Fill form using element IDs
        driver.find_element(By.ID, "email").send_keys("selenium_user@example.com")
        driver.find_element(By.ID, "marks").send_keys("88")

        branch_dropdown = Select(driver.find_element(By.ID, "branch"))
        branch_dropdown.select_by_value("CSE")

        driver.find_element(By.ID, "submitBtn").click()

        # Wait until result list becomes visible
        wait = WebDriverWait(driver, 5)
        result_list = wait.until(EC.visibility_of_element_located((By.ID, "collegeList")))

        assert "VIT, Pune" in result_list.text
    finally:
        driver.quit()

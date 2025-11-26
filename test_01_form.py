from selenium import webdriver
from selenium.webdriver.edge.service import Service as EdgeService
from selenium.webdriver.common.by import By


def test_form():
    edge_driver = r"C:\Users\user\Desktop\Edge\edgedriver_win32\
        msedgedriver.exe"
    driver = webdriver.Edge(service=EdgeService(edge_driver))

    driver.get(
        "https://bonigarcia.dev/selenium-webdriver-java/data-types.html")

    driver.find_element(By.NAME, 'first-name').send_keys('Иван')
    driver.find_element(By.NAME, 'last-name').send_keys('Петров')
    driver.find_element(By.NAME, 'address').send_keys('Ленина, 55-3')
    driver.find_element(By.NAME, 'e-mail').send_keys('test@skypro.com')
    driver.find_element(By.NAME, 'phone').send_keys('+7985899998787')
    driver.find_element(By.NAME, 'zip-code').send_keys('')
    driver.find_element(By.NAME, 'city').send_keys('Москва')
    driver.find_element(By.NAME, 'country').send_keys('Россия')
    driver.find_element(By.NAME, 'job-position').send_keys('QA')
    driver.find_element(By.NAME, 'company').send_keys('SkyPro')
    driver.find_element(By.CSS_SELECTOR, "[type='submit']").click()

    zip_code_field = driver.find_element(By.ID, 'zip-code')
    assert 'alert-danger' in zip_code_field.get_attribute('class')

    green_fields = [
        'first-name', 'last-name', 'address', 'e-mail', 'phone',
        'city', 'country', 'job-position', 'company']

    for field_id in green_fields:
        field = driver.find_element(By.ID, field_id)
        assert 'alert-success' in field.get_attribute('class')

    driver.quit()

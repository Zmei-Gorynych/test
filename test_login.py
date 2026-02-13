from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 10)

driver.get("https://the-internet.herokuapp.com/login")

# 1) Ввод логина/пароля
wait.until(EC.visibility_of_element_located((By.ID, "username"))).send_keys("tomsmith")
wait.until(EC.visibility_of_element_located((By.ID, "password"))).send_keys("SuperSecretPassword!")

# 2) Кнопка: контекст (форма) + type=submit
wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "form#login button[type='submit']"))).click()

# 3) Проверка результата: на странице появляется зелёное сообщение
msg = wait.until(EC.visibility_of_element_located((By.ID, "flash"))).text

print("MESSAGE:", msg)

assert "You logged into a secure area!" in msg

driver.quit()

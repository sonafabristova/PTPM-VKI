import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

print("1. Запускаем Chrome...")
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

print("2. Открываем сайт...")
driver.get("https://www.globalsqa.com/angularJs-protractor/SimpleCalculator/")

print("3. Ждем 15 секунд (не закрывай браузер)...")
time.sleep(15)

print("4. Пытаемся найти поле ввода...")
try:
    element = driver.find_element("css selector", "input[ng-model='first'], input[ng-model='a']")
    print("УСПЕХ! Поле найдено. Вводим текст...")
    element.send_keys("123")
    time.sleep(3)
except Exception as e:
    print(f"ОШИБКА: {e}")

print("5. Закрываем браузер.")
driver.quit()
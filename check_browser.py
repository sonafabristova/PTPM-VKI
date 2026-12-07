import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

print("Запускаем браузер...")
driver = webdriver.Edge()

print("Открываем сайт (например, Википедию)...")
driver.get("https://ru.wikipedia.org")

print("Ждем загрузки поля поиска...")
try:
    # Ждем до 10 секунд появления строки поиска
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "searchInput"))
    )
    print("УСПЕХ! Страница загрузилась, поле поиска найдено.")

    # Попробуем что-то ввести
    search_box = driver.find_element(By.ID, "searchInput")
    search_box.send_keys("Selenium")
    print("Текст введен.")

    time.sleep(3)  # Пауза, чтобы ты успела увидеть результат
except Exception as e:
    print(f"ОШИБКА: {e}")
finally:
    print("Закрываем браузер.")
    driver.quit()
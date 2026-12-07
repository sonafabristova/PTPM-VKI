import unittest
import os
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from pages.calculator_page import CalculatorPage


class TestCalculatorLocal(unittest.TestCase):
    def setUp(self):
        # Находим путь к нашему локальному HTML-файлу
        local_file = os.path.abspath(os.path.join(os.path.dirname(__file__), "calculator.html"))
        self.url = f"file://{local_file}"

        # Запускаем браузер
        service = Service(ChromeDriverManager().install())
        self.driver = webdriver.Chrome(service=service)

        # Создаем Page Object и открываем страницу
        self.page = CalculatorPage(self.driver)
        self.page.open(self.url)

    def tearDown(self):
        self.driver.quit()

    def test_addition(self):
        self.page.enter_first_number("5")
        self.page.enter_second_number("3")
        self.page.select_operation("+")
        self.page.click_go()
        result = self.page.get_result()
        self.assertIn("8", result)

    def test_subtraction(self):
        self.page.enter_first_number("10")
        self.page.enter_second_number("4")
        self.page.select_operation("-")
        self.page.click_go()
        result = self.page.get_result()
        self.assertIn("6", result)

    def test_multiplication(self):
        self.page.enter_first_number("6")
        self.page.enter_second_number("7")
        self.page.select_operation("*")
        self.page.click_go()
        result = self.page.get_result()
        self.assertIn("42", result)

    def test_division(self):
        self.page.enter_first_number("20")
        self.page.enter_second_number("4")
        self.page.select_operation("/")
        self.page.click_go()
        result = self.page.get_result()
        self.assertIn("5", result)

    def test_division_by_zero(self):
        self.page.enter_first_number("10")
        self.page.enter_second_number("0")
        self.page.select_operation("/")
        self.page.click_go()
        result = self.page.get_result()
        self.assertIn("null", result)

    def test_negative_numbers(self):
        self.page.enter_first_number("-15")
        self.page.enter_second_number("5")
        self.page.select_operation("+")
        self.page.click_go()
        result = self.page.get_result()
        self.assertIn("-10", result)


if __name__ == '__main__':
    unittest.main()
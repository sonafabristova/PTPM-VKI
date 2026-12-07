import unittest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from pages.calculator_page import CalculatorPage


class TestCalculator(unittest.TestCase):
    # @classmethod означает, что метод относится ко всему классу, а не к одному тесту
    @classmethod
    def setUpClass(cls):
        # Этот код выполнится ОДИН РАЗ перед всеми тестами
        service = Service(ChromeDriverManager().install())
        cls.driver = webdriver.Chrome(service=service)
        cls.page = CalculatorPage(cls.driver)
        # Открываем сайт ОДИН РАЗ
        cls.page.open("https://www.globalsqa.com/angularJs-protractor/SimpleCalculator/")

    @classmethod
    def tearDownClass(cls):
        # Этот код выполнится ОДИН РАЗ после всех тестов
        cls.driver.quit()

    def setUp(self):
        # Этот код выполняется ПЕРЕД КАЖДЫМ тестом.
        # Мы просто обновляем страницу (F5), чтобы очистить поля от прошлого теста
        self.driver.refresh()
        # Немного ждем, чтобы AngularJS перерисовал калькулятор
        import time
        time.sleep(1)

    def test_addition(self):
        self.page.enter_first_number("5")
        self.page.enter_second_number("3")
        self.page.select_operation("+")
        result = self.page.get_result()
        self.assertIn("8", result)

    def test_subtraction(self):
        self.page.enter_first_number("10")
        self.page.enter_second_number("4")
        self.page.select_operation("-")
        result = self.page.get_result()
        self.assertIn("6", result)

    def test_multiplication(self):
        self.page.enter_first_number("6")
        self.page.enter_second_number("7")
        self.page.select_operation("*")
        result = self.page.get_result()
        self.assertIn("42", result)

    def test_division(self):
        self.page.enter_first_number("20")
        self.page.enter_second_number("4")
        self.page.select_operation("/")
        result = self.page.get_result()
        self.assertIn("5", result)


if __name__ == '__main__':
    unittest.main()
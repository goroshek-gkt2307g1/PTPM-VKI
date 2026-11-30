import unittest
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.calculator_page import CalculatorPage

class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.get("https://www.globalsqa.com/angularJs-protractor/SimpleCalculator/")
        self.page = CalculatorPage(self.driver)
        
        #если поле "a" не появится на странице (от NoSuchElementException)
        WebDriverWait(self.driver, 15).until(
            EC.presence_of_element_located(self.page._field_a)
        )

    def tearDown(self):
        self.driver.quit()

    def test_add(self):
        self.page.enter_first_number(2)
        self.page.enter_second_number(10)
        self.page.select_operation("+")
        result = self.page.get_result_text()
        self.assertTrue(result.endswith("= 12"))

    def test_subtract(self):
        self.page.enter_first_number(100)
        self.page.enter_second_number(67)
        self.page.select_operation("-")
        result = self.page.get_result_text()
        self.assertTrue(result.endswith("= 33"))

    def test_multiply(self):
        self.page.enter_first_number(4)
        self.page.enter_second_number(2)
        self.page.select_operation("*")
        result = self.page.get_result_text()
        self.assertTrue(result.endswith("= 8"))

    def test_divide(self):
        self.page.enter_first_number(200)
        self.page.enter_second_number(2)
        self.page.select_operation("/")
        result = self.page.get_result_text()
        self.assertTrue(result.endswith("= 100"))

    def test_divide_by_zero(self):
        self.page.enter_first_number(10)
        self.page.enter_second_number(0)
        self.page.select_operation("/")
        result = self.page.get_result_text()
        self.assertTrue("null" in result)

    def test_negative_numbers(self):
        self.page.enter_first_number(-5)
        self.page.enter_second_number(3)
        self.page.select_operation("+")
        result = self.page.get_result_text()
        self.assertTrue(result.endswith("= -2"))

    def test_str_in_field(self):
        self.page.enter_first_number("abc")
        self.page.enter_second_number("def")
        self.page.select_operation("+")
        result = self.page.get_result_text()
        self.assertTrue(result, "null + null = null")

    def test_large_numbers(self):
        self.page.enter_first_number(999999)
        self.page.enter_second_number(1)
        self.page.select_operation("+")
        result = self.page.get_result_text()
        self.assertTrue(result.endswith("= 1000000"))

    def test_plus_one_button_a(self):
        self.page.click_plus_one_a()
        self.assertEqual(self.page.get_first_number(), "1")

    def test_minus_one_button_a(self):
        self.page.click_minus_one_a()
        self.assertEqual(self.page.get_first_number(), "-1")

    def test_plus_one_button_b(self):
        self.page.click_plus_one_b()
        self.assertEqual(self.page.get_second_number(), "1")

    def test_minus_one_button_b(self):
        self.page.click_minus_one_b()
        self.assertEqual(self.page.get_second_number(), "-1")
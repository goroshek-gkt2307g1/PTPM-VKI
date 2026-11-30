from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select


class CalculatorPage:
    def __init__(self, driver):
        self.driver = driver
        self._field_a = (By.CSS_SELECTOR, "input[ng-model='a']")
        self._field_b = (By.CSS_SELECTOR, "input[ng-model='b']")
        self._operation = (By.CSS_SELECTOR, "select[ng-model='operation']")
        self._result = (By.CSS_SELECTOR, "b.result")

        self._plus_one_a = (By.CSS_SELECTOR, "button[ng-click='inca()']")
        self._minus_one_a = (By.CSS_SELECTOR, "button[ng-click='deca()']")
        self._plus_one_b = (By.CSS_SELECTOR, "button[ng-click='incb()']")
        self._minus_one_b = (By.CSS_SELECTOR, "button[ng-click='decb()']")

    # * - распаковывает кортеж из инита в нужные аргументы

    def enter_first_number(self, number):
        element = self.driver.find_element(*self._field_a)
        element.clear()
        element.send_keys(str(number))  #selenium ждет строку
    
    def enter_second_number(self, number):
        element = self.driver.find_element(*self._field_b)
        element.clear()
        element.send_keys(str(number))

    def click_plus_one_a(self):
        self.driver.find_element(*self._plus_one_a).click()

    def click_minus_one_a(self):
        self.driver.find_element(*self._minus_one_a).click()

    def click_plus_one_b(self):
        self.driver.find_element(*self._plus_one_b).click()

    def click_minus_one_b(self):
        self.driver.find_element(*self._minus_one_b).click()

    def select_operation(self, op):
        element = self.driver.find_element(*self._operation)
        Select(element).select_by_value(op)

    def get_result_text(self):
        return self.driver.find_element(*self._result).text

    def get_first_number(self):
        return self.driver.find_element(*self._field_a).get_attribute("value")

    def get_second_number(self):
        return self.driver.find_element(*self._field_b).get_attribute("value")

    
    
        

    
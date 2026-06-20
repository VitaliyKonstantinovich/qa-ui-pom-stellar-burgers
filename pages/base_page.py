from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    def __init__(self, driver):
        self.driver = driver

    def open_page(self, url):
        self.driver.get(url)

    def wait_for_visibility(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )

    def wait_for_clickable(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable(locator)
        )

    def wait_for_invisibility(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.invisibility_of_element_located(locator)
        )

    def find_element(self, locator, timeout=10):
        return self.wait_for_visibility(locator, timeout)

    def find_elements(self, locator, timeout=10):
        self.wait_for_visibility(locator, timeout)
        return self.driver.find_elements(*locator)

    def click_when_clickable(self, locator, timeout=25):
        self.wait_for_clickable(locator, timeout).click()

    def click(self, locator, timeout=10):
        self.click_when_clickable(locator, timeout)

    def get_text(self, locator, timeout=10):
        return self.wait_for_visibility(locator, timeout).text

    def get_attribute(self, locator, attribute, timeout=10):
        return self.wait_for_visibility(locator, timeout).get_attribute(attribute)

    def is_visible(self, locator, timeout=5):
        try:
            self.wait_for_visibility(locator, timeout)
            return True
        except Exception:
            return False

    def get_current_url(self):
        return self.driver.current_url
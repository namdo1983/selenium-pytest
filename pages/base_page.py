from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    def __init__(self, driver):
        self.driver = driver

    # Hàm tìm kiếm element thông minh (có chờ đợi)
    def find(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.presence_of_element_located(locator)
        )

    # Hàm click an toàn
    def do_click(self, locator):
        element = self.find(locator)
        element.click()

    # Hàm nhập liệu an toàn
    def do_send_keys(self, locator, text):
        element = self.find(locator)
        element.clear()  # Xóa text cũ nếu có
        element.send_keys(text)

    # Hàm lấy text để verify
    def get_element_text(self, locator):
        element = self.find(locator)
        return element.text

    # Hàm lấy all items
    def get_label(self, locator):
        element = self.find(locator)
        return element.text

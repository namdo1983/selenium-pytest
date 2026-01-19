import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from pages.login_page import LoginPage


@pytest.fixture(scope="function")
def driver():
    # Setup: Khởi tạo driver
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    driver.maximize_window()

    # Trả về driver cho bài test sử dụng
    yield driver

    # Teardown: Tắt trình duyệt sau khi test xong
    driver.quit()


# Fixture này tự động đăng nhập trước
@pytest.fixture(scope="function")
def login_setup(driver):
    # 1. Mở trang web
    driver.get("https://www.saucedemo.com/")

    # 2. Thực hiện Login
    login_page = LoginPage(driver)
    login_page.login("standard_user", "secret_sauce")

    # 3. Đảm bảo login thành công trước khi trả về (Optional check)
    assert "inventory.html" in driver.current_url

    # 4. Trả driver đã login cho bài test
    yield driver

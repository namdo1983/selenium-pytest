import pytest
from pages.login_page import LoginPage

# -----------------------------------------------------------
# DATA TEST: [Username, Password, Kết quả mong đợi (URL hoặc Lỗi)]
# -----------------------------------------------------------
login_data = [
    # Case 1: Đăng nhập thành công (User chuẩn)
    ("standard_user", "secret_sauce", "inventory.html", None),
    # Case 2: Sai mật khẩu
    ("standard_user", "wrong_password", None, "Username and password do not match"),
    # Case 3: User bị khóa (Locked out)
    ("locked_out_user", "secret_sauce", None, "Sorry, this user has been locked out"),
    # Case 4: Để trống Username
    ("", "secret_sauce", None, "Username is required"),
    # Case 5: Để trống Password
    ("standard_user", "", None, "Password is required"),
]


# -----------------------------------------------------------
# TEST FUNCTION
# -----------------------------------------------------------
@pytest.mark.parametrize("username, password, expected_url, expected_error", login_data)
def test_login_scenarios(driver, username, password, expected_url, expected_error):
    # 1. Mở trang web
    driver.get("https://www.saucedemo.com/")
    login_page = LoginPage(driver)

    # 2. Thực hiện hành động login
    login_page.login(username, password)

    # 3. Kiểm tra kết quả (Phân nhánh dựa trên data đầu vào)
    if expected_url:
        # Nếu mong đợi thành công -> Check URL thay đổi
        assert expected_url in driver.current_url, (
            f"Lẽ ra phải chuyển đến {expected_url}"
        )
    else:
        # Nếu mong đợi thất bại -> Check thông báo lỗi hiển thị
        actual_message = login_page.get_error_message()
        assert expected_error in actual_message, (
            f"Lỗi hiển thị không đúng. Thực tế: {actual_message}"
        )

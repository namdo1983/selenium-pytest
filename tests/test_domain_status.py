import pytest
from pages.status_page import StatusPage
from loguru import logger

# Danh sách domain cần kiểm tra
# Bao gồm cả link sống và link chết để test try/except
domain_list = [
    ("https://www.google.com"),  # Domain sống
    ("https://www.saucedemo.com"),  # Domain sống
    ("https://this-domain-fail.com"),  # Domain không tồn tại (sẽ gây lỗi)
    (
        "https://httpbin.org/status/404"
    ),  # Link trả về 404 (vẫn load được nhưng nội dung lỗi)
]


@pytest.mark.parametrize("url", domain_list)
def test_domain_health_check(driver, url):
    print(f"\n[Checking]: {url} ...")

    # Khởi tạo page
    status_page = StatusPage(driver)

    # Gọi hàm check
    is_success, message = status_page.check_connection(url)

    # In kết quả ra console để dễ debug
    logger.debug(f"Result: {message}")

    # Assert logic:
    # Nếu bạn muốn test FAIL khi gặp domain chết, dùng assert
    # Nếu bạn chỉ muốn log lại mà không làm fail test, hãy dùng if/else và ghi log

    # Ở đây mình demo cách Assert mềm (Soft Assert):
    # Nếu link chết thì test case này fail, nhưng không ảnh hưởng các test case khác
    if "this-domain-fail" in url:
        # Với case cố tình sai, ta mong đợi nó False
        assert not is_success, "Lẽ ra domain này phải lỗi nhưng lại vào được!"
    else:
        # Với case thường, ta mong đợi nó True
        assert is_success, f"Không thể truy cập {url}. Lỗi: {message}"

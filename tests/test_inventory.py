from pages.inventory_page import InventoryPage
import pytest


# 1. Tạo fixture trả về đối tượng InventoryPage đã khởi tạo
# Fixture này yêu cầu 'login_setup' chạy trước để có driver
@pytest.fixture
def inventory(login_setup):
    driver = login_setup
    return InventoryPage(driver)


# # Chú ý tham số: 'login_setup' (Thay vì chỉ dùng 'driver')
# def test_inventory_items_count(login_setup):
#     driver = login_setup  # Driver lúc này đã login rồi

#     inventory_page = InventoryPage(driver)

#     # Test 1: Kiểm tra xem đã vào đúng trang chưa
#     assert "Products" in inventory_page.get_page_title()

#     # Test 2: Đếm xem có đúng là có 6 sản phẩm không
#     count = inventory_page.get_number_of_items()
#     assert count == 6, f"Mong đợi 6 sản phẩm, nhưng tìm thấy {count}"


# def test_add_item_to_cart(login_setup):
#     driver = login_setup
#     inventory_page = InventoryPage(driver)

#     # Hành động: Thêm balo vào giỏ
#     inventory_page.add_backpack_to_cart()

#     # Kiểm tra: Số '1' xuất hiện trên icon giỏ hàng
#     badge_text = inventory_page.get_cart_badge_text()
#     assert badge_text == "1"


# 2. Các bài test bây giờ chỉ cần gọi tên fixture 'inventory'
# Pytest sẽ tự động truyền instance đã khởi tạo vào
def test_inventory_items_count(inventory):
    # KHÔNG CẦN dòng này nữa: inventory_page = InventoryPage(driver)

    # Test 1: Kiểm tra title
    assert "Products" in inventory.get_page_title()

    # Test 2: Đếm sản phẩm
    count = inventory.get_number_of_items()
    assert count == 6, f"Mong đợi 6 sản phẩm, nhưng tìm thấy {count}"


def test_add_item_to_cart(inventory):
    # Hành động
    inventory.add_backpack_to_cart()

    # Kiểm tra
    badge_text = inventory.get_cart_badge_text()
    assert badge_text == "1"

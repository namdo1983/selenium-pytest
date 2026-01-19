import json
import os
import pytest
from pages.inventory_page import InventoryPage


@pytest.fixture
def inventory(login_setup):
    driver = login_setup
    return InventoryPage(driver)


# Sử dụng lại fixture 'inventory' mà chúng ta đã tạo ở bước trước
# (Nếu bạn để fixture ở conftest.py thì không cần import gì thêm)
def test_export_inventory_to_json(inventory):
    # 1. Gọi hàm lấy dữ liệu từ Page Object
    print("\nDang cao du lieu tu web...")
    data = inventory.get_all_products_data()

    # 2. Xuất ra file JSON
    file_name = "items.json"

    # 'w': write mode, 'encoding=utf-8': hỗ trợ tiếng Việt nếu có
    with open(file_name, "w", encoding="utf-8") as f:
        # ensure_ascii=False để hiển thị đúng ký tự đặc biệt
        # indent=4 để format json đẹp, dễ đọc
        json.dump(data, f, ensure_ascii=False, indent=4)

    print(f"Da xuat {len(data)} san pham ra file {file_name}")

    # 3. (Tuỳ chọn) Assert để đảm bảo file đã được tạo
    assert os.path.exists(file_name)
    assert len(data) > 0

# 🚀 Selenium Python Automation Framework (POM)

Dự án kiểm thử tự động (Automation Testing) sử dụng **Selenium WebDriver** và **Pytest**, được thiết kế theo mô hình **Page Object Model (POM)** để dễ dàng bảo trì và mở rộng. Quản lý gói (package) và môi trường ảo thông qua **uv**.

## 🛠 Công nghệ sử dụng
- **Ngôn ngữ:** Python 3.12+
- **Framework:** Pytest + pytest-xdist (parallel)
- **Driver:** Selenium WebDriver + webdriver-manager
- **Quản lý Package/Env:** uv (Siêu nhanh, thay thế pip/poetry)
- **Design Pattern:** Page Object Model (POM)
- **Logging:** Loguru

---

## 📂 Cấu trúc dự án

```text
selenium-pytest/
├── .venv/                      # Môi trường ảo (do uv tự tạo)
├── pages/                      # PAGE OBJECTS (Định nghĩa UI & Action)
│   ├── base_page.py            # Class cha: chứa các hàm wrapper chung
│   ├── login_page.py           # Class trang Login
│   ├── inventory_page.py       # Class trang Danh sách sản phẩm
│   └── status_page.py          # Class kiểm tra health check domain
├── tests/                      # TEST SCRIPTS (Chứa logic kiểm thử)
│   ├── test_login.py           # Test chức năng đăng nhập
│   ├── test_inventory.py       # Test chức năng giỏ hàng
│   ├── test_domain_status.py   # Test check status code/domain
│   └── test_export_json.py     # Test trích xuất dữ liệu ra JSON
├── conftest.py                 # Cấu hình Pytest (Fixtures, Setup/Teardown)
├── pytest.ini                  # Config mặc định cho pytest
├── pyproject.toml              # File quản lý dependency của uv
├── uv.lock                     # File khóa version của uv
├── items.json                  # File kết quả xuất ra (nếu chạy test export)
└── README.md                   # Hướng dẫn sử dụng
```

---

## 📦 Cài đặt UV (Package Manager)

### Windows (PowerShell)
```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

### macOS / Linux
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### Cài qua pip (nếu đã có Python)
```bash
pip install uv
```

> **Kiểm tra cài đặt:** `uv --version`

---

## ⚙️ Setup Môi Trường

### 1. Clone project
```bash
git clone <repository-url>
cd selenium-pytest
```

### 2. Tạo môi trường ảo + cài dependencies (1 lệnh duy nhất)
```bash
uv sync
```
> Lệnh này sẽ tự động:
> - Tạo `.venv/` nếu chưa có
> - Cài tất cả dependencies từ `pyproject.toml`
> - Lock version vào `uv.lock`

### 3. Kích hoạt môi trường ảo (Tùy chọn)
```bash
# Windows (PowerShell)
.\.venv\Scripts\Activate.ps1

# Windows (CMD)
.\.venv\Scripts\activate.bat

# macOS / Linux
source .venv/bin/activate
```

> **Lưu ý:** Với UV, bạn có thể chạy trực tiếp bằng `uv run` mà **không cần activate**!

---

## 🧪 Các Cách Chạy Tests

### Cách 1: Chạy với UV (Khuyến nghị)
```bash
# Chạy tất cả tests
uv run pytest

# Chạy với output chi tiết
uv run pytest -v

# Chạy với output rất chi tiết + hiển thị print()
uv run pytest -vs
```

### Cách 2: Chạy sau khi activate môi trường
```bash
# Activate trước (xem mục Setup)
pytest
pytest -v
pytest -vs
```

---

## 🎯 Chạy Tests Theo Điều Kiện

### Chạy theo file cụ thể
```bash
uv run pytest tests/test_login.py
uv run pytest tests/test_inventory.py
uv run pytest tests/test_domain_status.py
uv run pytest tests/test_export_json.py
```

### Chạy theo tên test function
```bash
# Chạy test có tên chứa "login"
uv run pytest -k "login"

# Chạy test có tên chứa "inventory" hoặc "export"
uv run pytest -k "inventory or export"

# Chạy test KHÔNG chứa "slow"
uv run pytest -k "not slow"
```

### Chạy theo marker
```bash
# Chạy test có marker @pytest.mark.smoke
uv run pytest -m smoke

# Chạy test có marker @pytest.mark.regression
uv run pytest -m regression
```

### Chạy theo thư mục
```bash
uv run pytest tests/
uv run pytest pages/  # Nếu có tests trong pages
```

---

## ⚡ Chạy Tests Song Song (Parallel)

Project đã cài sẵn `pytest-xdist` để chạy parallel:

```bash
# Chạy với 4 workers
uv run pytest -n 4

# Tự động detect số CPU cores
uv run pytest -n auto

# Chạy parallel với output chi tiết
uv run pytest -n auto -v

# Chạy parallel một file cụ thể
uv run pytest tests/test_domain_status.py -n 4
```

---

## 📊 Các Options Hữu Ích Khác

```bash
# Dừng ngay khi gặp lỗi đầu tiên
uv run pytest -x

# Dừng sau 3 lỗi
uv run pytest --maxfail=3

# Chạy lại tests failed lần trước
uv run pytest --lf

# Chạy tests failed trước, rồi mới chạy passed
uv run pytest --ff

# Hiển thị 10 tests chậm nhất
uv run pytest --durations=10

# Xuất report HTML (cần cài pytest-html)
uv run pytest --html=report.html

# Chạy không capture output (thấy print ngay)
uv run pytest -s
```

---

## 🔧 Quản Lý Dependencies với UV

```bash
# Thêm package mới
uv add <package-name>

# Thêm package dev-only
uv add --dev <package-name>

# Xóa package
uv remove <package-name>

# Update tất cả packages
uv lock --upgrade

# Xem tree dependencies
uv tree
```


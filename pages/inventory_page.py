from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from loguru import logger


class InventoryPage(BasePage):
    # Locators
    INVENTORY_ITEMS = (By.CLASS_NAME, "inventory_item")
    ADD_TO_CART_BTN = (By.ID, "add-to-cart-sauce-labs-backpack")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    PAGE_TITLE = (By.CLASS_NAME, "title")

    ITEM_NAME = (By.CLASS_NAME, "inventory_item_name")
    ITEM_DESC = (By.CLASS_NAME, "inventory_item_desc")
    ITEM_PRICE = (By.CLASS_NAME, "inventory_item_price")

    # Actions
    def get_number_of_items(self):
        # Lưu ý: Cần dùng find_elements (số nhiều) của driver
        # Bạn có thể thêm hàm find_all vào BasePage, nhưng ở đây tôi gọi trực tiếp cho đơn giản
        items = self.driver.find_elements(*self.INVENTORY_ITEMS)
        logger.debug(f"items: {len(items)}")
        return len(items)

    def add_backpack_to_cart(self):
        self.do_click(self.ADD_TO_CART_BTN)

    def get_cart_badge_text(self):
        return self.get_element_text(self.CART_BADGE)

    def get_page_title(self):
        return self.get_element_text(self.PAGE_TITLE)

    def get_all_products_data(self):
        """
        Lấy toàn bộ dữ liệu sản phẩm trả về dạng List of Dictionaries
        """
        # 1. Tìm tất cả các thẻ chứa sản phẩm
        items = self.driver.find_elements(*self.INVENTORY_ITEMS)

        results = []

        # 2. Duyệt qua từng sản phẩm để bóc tách thông tin
        for item in items:
            # Lưu ý: Tìm element con từ 'item' chứ không phải từ 'self.driver'
            title = item.find_element(*self.ITEM_NAME).text
            desc = item.find_element(*self.ITEM_DESC).text
            price = item.find_element(*self.ITEM_PRICE).text

            # 3. Gom vào dictionary
            product_info = {"title": title, "desc": desc, "price": price}
            results.append(product_info)

        return results

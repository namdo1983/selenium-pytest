from selenium.common.exceptions import WebDriverException
from pages.base_page import BasePage


class StatusPage(BasePage):
    def check_connection(self, url, timeout=30):
        """
        Thử truy cập vào URL.
        Trả về: (Trạng thái True/False, Tin nhắn lỗi hoặc Title trang)
        """
        # Đặt thời gian chờ tối đa khi load trang (ví dụ: 5 giây)
        # Nếu quá 5s mà trang chưa load xong -> tính là lỗi
        self.driver.set_page_load_timeout(timeout)

        try:
            # Cố gắng truy cập
            self.driver.get(url)

            # Nếu không lỗi, lấy title để làm bằng chứng
            page_title = self.driver.title
            return True, f"OK - Title: {page_title}"

        except WebDriverException as e:
            # Nếu có lỗi (sai domain, rớt mạng, timeout) -> Bắt lỗi tại đây
            return False, f"FAILED - Error: {str(e)}"

        finally:
            # (Tùy chọn) Reset lại timeout về mặc định nếu cần cho các test sau
            self.driver.set_page_load_timeout(30)

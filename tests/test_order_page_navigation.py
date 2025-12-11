import allure
from selenium import webdriver
from pages.order_page import OrderPage


class TestOrderNavigation:

    driver = None

    def setup_method(self, method):
        self.driver = webdriver.Firefox()
    
    def teardown_method(self, method):
        self.driver.quit()

    @allure.title("Проверка редиректа на страницу Дзена через клик по лого Яндекс")
    def test_click_on_yandex_logo_redirects_to_zen_page(self):
        self.driver.get("https://qa-scooter.praktikum-services.ru/order")
        order_page = OrderPage(self.driver)
        order_page.click_yandex_logo()
        order_page.swith_to_new_tab()

        order_page.wait_url_contains("//dzen.ru")

        current_url = order_page.get_current_url()
        assert 'https://dzen.ru/' in current_url

    @allure.title("Проверка редиректа на главную страницу через клик по лого Самокат")
    def test_click_on_scooter_logo_redirects_to_main_page(self):
        self.driver.get("https://qa-scooter.praktikum-services.ru/order")
        order_page = OrderPage(self.driver)
        order_page.click_scooter_logo()

        current_url = order_page.get_current_url()
        assert current_url == "https://qa-scooter.praktikum-services.ru/"
        
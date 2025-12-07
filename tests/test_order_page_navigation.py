import allure
from selenium import webdriver
from pages.order_page import OrderPage
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class TestOrderNavigation:

    driver = None

    @classmethod
    def setup_class(cls):
        cls.driver = webdriver.Firefox()


    @allure.title("Проверка редиректа на страницу Дзена через клик по лого Яндекс")
    def test_click_on_yandex_logo_redirects_to_zen_page(self):
        self.driver.get("https://qa-scooter.praktikum-services.ru/order")
        order_page = OrderPage(self.driver)
        order_page.click_yandex_logo()
        order_page.swith_to_new_tab()

        WebDriverWait(self.driver, 10).until(EC.url_contains("//dzen.ru"))

        current_url = self.driver.current_url
        assert 'https://dzen.ru/' in current_url

    @allure.title("Проверка редиректа на главную страницу через клик по лого Самокат")
    def test_click_on_scooter_logo_redirects_to_main_page(self):
        self.driver.get("https://qa-scooter.praktikum-services.ru/order")
        OrderPage(self.driver).click_scooter_logo()
        current_url = self.driver.current_url

        assert current_url == "https://qa-scooter.praktikum-services.ru/"


    @classmethod
    def teardown_class(cls):
        cls.driver.quit()

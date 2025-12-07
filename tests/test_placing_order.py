import pytest
import allure
from selenium import webdriver
from pages.main_page import ScooterMainPage
from pages.order_page import OrderPage
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class TestOrderFlow:

    driver = None

    @classmethod
    def setup_class(cls):
        cls.driver = webdriver.Firefox()


    ordering_flow_data = [["header_button", 
                           {"name": "Иван", "lastname": "Иванов", 
                           "address": "Москва, ул. Ельнинская, д32", 
                           "station": 50, "phone": "+79160001122", 
                           "date": "01.12.2025", "period": 1, 
                           "color": 0, "comment": "Набрать за 10 мин. до доставки"}],
                           ["bottom_button", 
                            {"name": "Артём", "lastname": "Артёмченко", 
                            "address": "Колымажный переулок, 10, Москва", 
                            "station": 77, "phone": "+79251337252",
                            "date": "05.12.2025", "period": 3, 
                            "color": 1, "comment": "Осторожно! Добрая собака!"}]]
    
    @allure.title("Позитивная проверка сценария размещения заказа с вводом корректных данных")
    @pytest.mark.parametrize("entry_point,data", ordering_flow_data)
    def test_successful_order_placement_with_correct_data(self, entry_point, data):
        self.driver.get("https://qa-scooter.praktikum-services.ru/")
        main_page = ScooterMainPage(self.driver)

        if entry_point == "header_button":
            main_page.click_header_order_button()
        else:
            main_page.click_bottom_order_button()

        order_page = OrderPage(self.driver)
        order_page.fill_personal_information(data["name"], data["lastname"], data["address"], 
                                             data["station"], data["phone"])
        
        order_page.fill_rental_information(data["date"], data["period"], 
                                           data["color"], data["comment"])

        order_page.wait_for_confirmation_window()
        order_page.click_confirm_button()
        order_page.wair_for_success_window()

        assert self.driver.find_element(*order_page.success_window).is_displayed()


    @classmethod
    def teardown_class(cls):
        cls.driver.quit()

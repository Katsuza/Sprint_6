import pytest
import allure
from selenium import webdriver
from pages.main_page import ScooterMainPage
from pages.order_page import OrderPage


class TestOrderFlow:

    driver = None

    def setup_method(self, method):
        self.driver = webdriver.Firefox()
    
    def teardown_method(self, method):
        self.driver.quit()

    ordering_flow_data = [{"entry_point": lambda page: page.click_header_order_button(), 
                           "name": "Иван", "lastname": "Иванов", 
                           "address": "Москва, ул. Ельнинская, д32", 
                           "station": 50, "phone": "+79160001122", 
                           "date": "01.12.2025", "period": 1, 
                           "color": 0, "comment": "Набрать за 10 мин. до доставки"},
                           {"entry_point": lambda page: page.click_bottom_order_button(), 
                            "name": "Артём", "lastname": "Артёмченко", 
                            "address": "Колымажный переулок, 10, Москва", 
                            "station": 77, "phone": "+79251337252",
                            "date": "05.12.2025", "period": 3, 
                            "color": 1, "comment": "Осторожно! Добрая собака!"}]
    
    @allure.title("Позитивная проверка сценария размещения заказа с вводом корректных данных")
    @pytest.mark.parametrize("data", ordering_flow_data)
    def test_successful_order_placement_with_correct_data(self, data):
        self.driver.get("https://qa-scooter.praktikum-services.ru/")
        main_page = ScooterMainPage(self.driver)

        data["entry_point"](main_page)

        order_page = OrderPage(self.driver)
        order_page.fill_personal_information(data["name"], data["lastname"], data["address"], 
                                             data["station"], data["phone"])
        
        order_page.fill_rental_information(data["date"], data["period"], 
                                           data["color"], data["comment"])

        order_page.wait_for_confirmation_window()
        order_page.click_confirm_button()
        order_page.wair_for_success_window()

        order_page.check_success_window_isdisplayed()

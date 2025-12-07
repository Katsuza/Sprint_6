from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import allure

class OrderPage:
    yandex_logo = [By.CLASS_NAME, "Header_LogoYandex__3TSOI"]
    scooter_logo = [By.CLASS_NAME, "Header_LogoScooter__3lsAR"]

    name_field = [By.XPATH, "//input[@placeholder='* Имя']"]
    lastname_field = [By.XPATH, "//input[@placeholder='* Фамилия']"]
    address_field = [By.XPATH, "//input[@placeholder='* Адрес: куда привезти заказ']"]
    metro_station_field = [By.XPATH, "//input[@placeholder='* Станция метро']"]
    metro_station_list = [By.CLASS_NAME, "select-search__row"]
    phone_field = [By.XPATH, "//input[@placeholder='* Телефон: на него позвонит курьер']"]
    button_next = [By.XPATH, "//button[text()='Далее']"]

    date_field = [By.XPATH, "//input[@placeholder='* Когда привезти самокат']"]
    rental_period_field = [By.XPATH, "//div[text()='* Срок аренды']"]
    rental_period_options = [By.CLASS_NAME, "Dropdown-option"]
    color_checkbox_options = [By.CLASS_NAME, "Checkbox_Label__3wxSf"]
    comment_field = [By.XPATH, "//input[@placeholder='Комментарий для курьера']"]
    button_order = [By.XPATH, "//button[text()='Заказать' and @class='Button_Button__ra12g Button_Middle__1CSJM']"]

    confirm_window = [By.XPATH, "//div[text()='Хотите оформить заказ?']"]
    confirm_button = [By.XPATH, "//button[text()='Да']"]

    success_window = [By.XPATH, "//div[text()='Заказ оформлен']"]

    def __init__(self, driver):
        self.driver = driver

    @allure.step("Кликаем на лого Яндекс")
    def click_yandex_logo(self):
        self.driver.find_element(*self.yandex_logo).click()

    @allure.step("Кликаем на лого Самокат")
    def click_scooter_logo(self):
        self.driver.find_element(*self.scooter_logo).click()

    @allure.step("Заполняем поле Имя")
    def set_name(self, name):
        self.driver.find_element(*self.name_field).send_keys(name)
    
    @allure.step("Заполняем поле Фамилия")
    def set_lastname(self, lastname):
        self.driver.find_element(*self.lastname_field).send_keys(lastname)

    @allure.step("Заполняем поле для адреса")
    def set_address(self, address):
        self.driver.find_element(*self.address_field).send_keys(address)
    
    @allure.step("Открываем список станций метро")
    def open_station_list(self):
        self.driver.find_element(*self.metro_station_field).click()
        WebDriverWait(self.driver, 5).until(EC.presence_of_all_elements_located(self.metro_station_list))

    @allure.step("Выбираем станцию метро")
    def select_station(self, station_index):
        station_list = self.driver.find_elements(*self.metro_station_list)
        self.driver.execute_script("arguments[0].scrollIntoView();", station_list[station_index])
        station_list[station_index].click()
    
    @allure.step("Заполняем поле с номером телефона")
    def set_phone(self, phone):
        self.driver.find_element(*self.phone_field).send_keys(phone)
    
    @allure.step("Кликаем кнопку Далее")
    def click_next_button(self):
        self.driver.find_element(*self.button_next).click()

    @allure.step("Заполняем поле с датой доставки самоката")
    def set_date(self, date):
        self.driver.find_element(*self.date_field).send_keys(date)
        self.driver.find_element(*self.date_field).send_keys(Keys.ENTER)

    @allure.step("Кликаем по полю выбора продолжительности аренды")
    def click_rental_period_field(self):
        self.driver.find_element(*self.rental_period_field).click()
    
    @allure.step("Выбираем на сколько суток хотим арендовать")
    def set_rental_period_option(self, days):
        options = self.driver.find_elements(*self.rental_period_options)
        options[days].click()

    @allure.step("Выбираем в чек-боксе цвет самоката") 
    def set_color(self, color_option):
        colors = self.driver.find_elements(*self.color_checkbox_options)
        colors[color_option].click()
    
    @allure.step("Заполняем поле для комментария")
    def set_comment(self, comment_text=None):
        self.driver.find_element(*self.comment_field).send_keys(comment_text)
    
    @allure.step("Кликаем кнопку Заказать")
    def click_order_button(self):
        self.driver.find_element(*self.button_order).click()

    @allure.step("Ожидаем загрузки окна подтверждения заказа")
    def wait_for_confirmation_window(self):
        WebDriverWait(self.driver, 5).until(EC.visibility_of_element_located(self.confirm_window))
    
    @allure.step("Ожидаем загрузки окна с сообщением об успешном оформлении заказа")
    def wair_for_success_window(self):
        WebDriverWait(self.driver, 5).until(EC.visibility_of_element_located(self.success_window))
    
    @allure.step("Кликаем по кнопке Подствердить")
    def click_confirm_button(self):
        self.driver.find_element(*self.confirm_button).click()

    @allure.step("Проверяем появление окна с сообщением об успешном оформлении заказа")
    def check_success_window_isdisplayed(self):
        assert self.driver.find_element(*self.success_window).is_displayed()

    def swith_to_new_tab(self):
        self.driver.switch_to.window(self.driver.window_handles[-1])

    @allure.step("Заполнряем поля в окне с личной информацией")
    def fill_personal_information(self, name, lastname, address, station, phone):
        self.set_name(name)
        self.set_lastname(lastname)
        self.set_address(address)
        self.open_station_list()
        self.select_station(station)
        self.set_phone(phone)
        self.click_next_button()
    
    @allure.step("Заполняем поля с информацией о аренде самоката")
    def fill_rental_information(self, date, days, color_option, comment_text=None):
        self.set_date(date)
        self.click_rental_period_field()
        self.set_rental_period_option(days)
        self.set_color(color_option)
        self.set_comment(comment_text)
        self.click_order_button()

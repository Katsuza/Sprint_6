from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import allure


class ScooterMainPage(BasePage):
    header_order_button = [By.XPATH, "//button[@class='Button_Button__ra12g']"]
    bottom_order_button = [By.XPATH, "(//button[contains(text(),'Заказать')])[last()]"]
    faq_questions = [By.CSS_SELECTOR, "div.accordion__button"]
    faq_answers = [By.CSS_SELECTOR, "div.accordion__panel"]

    def __init__(self, driver):
        self.driver = driver
    
    @allure.step("Кликаем по вопросу в разделе Вопросы о важном")
    def click_faq_question_button(self, index):
        buttons = self.finds(self.faq_questions)
        self.scroll_to(buttons[index])
        self.wait_clickable(buttons[index])
        buttons[index].click()
    
    @allure.step("Получаем текст ответа на выбранный вопрос")
    def get_faq_answer_text_by_index(self, index):
        answers = self.finds(self.faq_answers)
        return answers[index].text
    
    @allure.step("Кликаем по кнопке Заказать в шапке главной страницы")
    def click_header_order_button(self):
        self.click(self.header_order_button)
    
    @allure.step("Кликаем по кнопке Заказать внизу главной страницы")
    def click_bottom_order_button(self):
        button = self.find(self.bottom_order_button)
        self.scroll_down()
        self.wait_visible(self.bottom_order_button)
        self.scroll_to(button)
        button.click()
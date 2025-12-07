from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import allure


class ScooterMainPage:
    header_order_button = [By.XPATH, "//button[@class='Button_Button__ra12g']"]
    bottom_order_button = [By.XPATH, "(//button[contains(text(),'Заказать')])[last()]"]
    faq_questions = [By.CSS_SELECTOR, "div.accordion__button"]
    faq_answers = [By.CSS_SELECTOR, "div.accordion__panel"]

    def __init__(self, driver):
        self.driver = driver
    
    @allure.step("Кликаем по вопросу в разделе Вопросы о важном")
    def click_faq_question_button(self, index):
        buttons = self.driver.find_elements(*self.faq_questions)
        self.driver.execute_script("arguments[0].scrollIntoView();", buttons[index])
        WebDriverWait(self.driver, 5).until(EC.element_to_be_clickable(buttons[index]))
        buttons[index].click()
    
    @allure.step("Получаем текст ответа на выбранный вопрос")
    def get_faq_answer_text_by_index(self, index):
        answers = self.driver.find_elements(*self.faq_answers)
        return answers[index].text
    
    @allure.step("Кликаем по кнопке Заказать в шапке главной страницы")
    def click_header_order_button(self):
        self.driver.find_element(*self.header_order_button).click()
    
    @allure.step("Кликаем по кнопке Заказать внизу главной страницы")
    def click_bottom_order_button(self):
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        button = WebDriverWait(self.driver, 5).until(EC.visibility_of_element_located(self.bottom_order_button))
        self.driver.execute_script("arguments[0].scrollIntoView();", button)
        button.click()
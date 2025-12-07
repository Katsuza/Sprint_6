from selenium import webdriver
from pages.main_page import ScooterMainPage
import pytest
import allure


class TestsMainPageFaq:
    
    driver = None


    @classmethod
    def setup_class(cls):
        cls.driver = webdriver.Firefox()

    answer_text = [
        'Сутки — 400 рублей. Оплата курьеру — наличными или картой.',
        'Пока что у нас так: один заказ — один самокат. Если хотите покататься с друзьями, можете просто сделать несколько заказов — один за другим.',
        'Допустим, вы оформляете заказ на 8 мая. Мы привозим самокат 8 мая в течение дня. Отсчёт времени аренды начинается с момента, когда вы оплатите заказ курьеру. Если мы привезли самокат 8 мая в 20:30, суточная аренда закончится 9 мая в 20:30.',
        'Только начиная с завтрашнего дня. Но скоро станем расторопнее.',
        'Пока что нет! Но если что-то срочное — всегда можно позвонить в поддержку по красивому номеру 1010.',
        "Самокат приезжает к вам с полной зарядкой. Этого хватает на восемь суток — даже если будете кататься без передышек и во сне. Зарядка не понадобится.",
        "Да, пока самокат не привезли. Штрафа не будет, объяснительной записки тоже не попросим. Все же свои.",
        "Да, обязательно. Всем самокатов! И Москве, и Московской области."
    ]

    @allure.title("Проверка соответсвия текста в разделе Вопросы о важном")
    @pytest.mark.parametrize("index,expected_answer", list(enumerate(answer_text)))
    def test_question(self, index, expected_answer):
        self.driver.get("https://qa-scooter.praktikum-services.ru/")
        main_page = ScooterMainPage(self.driver)

        main_page.click_faq_question_button(index)
        answer = main_page.get_faq_answer_text_by_index(index)

        assert answer == expected_answer

    @classmethod
    def teardown_class(cls):
        cls.driver.quit()

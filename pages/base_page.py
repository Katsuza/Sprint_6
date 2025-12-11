from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    def __init__(self, driver):
        self.driver = driver
    
    def find(self, element):
        return self.driver.find_element(*element)
    
    def finds(self, element):
        return self.driver.find_elements(*element)
    
    def click(self, element):
        el = self.find(element)
        el.click()
    
    def send_keys(self, element, text):
        el = self.find(element)
        el.send_keys(text)
    
    def wait_visible(self, element):
        WebDriverWait(self.driver, 5).until(EC.visibility_of_element_located(element))
    
    def wait_presence(self, element):
        WebDriverWait(self.driver, 5).until(EC.presence_of_all_elements_located(element))

    def wait_clickable(self, element):
        WebDriverWait(self.driver, 5).until(EC.element_to_be_clickable(element))
    
    def wait_url_contains(self, url):
        WebDriverWait(self.driver, 10).until(EC.url_contains(url))

    def scroll_to(self, element):
        self.driver.execute_script("arguments[0].scrollIntoView();", element)
    
    def scroll_down(self):
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    
    def swith_to_new_tab(self):
        self.driver.switch_to.window(self.driver.window_handles[-1])
    
    def get_current_url(self):
        return self.driver.current_url
    
    
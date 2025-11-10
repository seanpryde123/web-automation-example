from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common import keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
import os

class WebAuto:
    def __init__(self):
        #load options
        chrome_options = Options()
        #chrome_options.add_argument("-- disable-search-engine-choice-screen")

        downloads_path = os.getcwd()
        prefs = {'download.default_directory': downloads_path }
        chrome_options.add_experimental_option("prefs", prefs)


        #load webdriver
        service = Service("chromedriver-win32/chromedriver.exe")
        self.driver = webdriver.Chrome(options = chrome_options, service = service)


    def login(self, username, password):
        self.driver.get("https://demoqa.com/login")
        #locate username and password fields and login button
        username_field = WebDriverWait(self.driver, 15).until(EC.visibility_of_element_located((By.ID, "userName")))
        password_field = WebDriverWait(self.driver, 15).until(EC.visibility_of_element_located((By.ID, "password")))
        login_button = WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.ID, "login")))

        #fill in username and password and click login button
        username_field.send_keys("seanpryde")
        password_field.send_keys("Password!123")
        login_button.click()


    def fill_text_fields(self,name, email, c_address, p_address):
        #fill in text box fields
        """
        name = 'P Sherman',
        email = 'PSherman123@SHerman.com',
        c_address = 'P Sherman, 42 Wallaby Way, Sydney',
        p_address = 'P Sherman, 42 Wallaby Way, Sydney, Australia, AU45 7TX'
        """
        # locate elements dropdown and text box element
        elements_button = WebDriverWait(self.driver, 15).until(EC.visibility_of_element_located((By.XPATH, '//*[@id="app"]/div/div/div/div[1]/div/div/div[1]/span/div')))
        elements_button.click()

        text_box_button = WebDriverWait(self.driver, 15).until(EC.visibility_of_element_located((By.XPATH, '//*[@id="item-0"]')))
        text_box_button.click()

        # locate text box fields
        self.name_field = WebDriverWait(self.driver, 15).until(EC.visibility_of_element_located((By.ID, "userName")))
        self.email_field = WebDriverWait(self.driver, 15).until(EC.visibility_of_element_located((By.ID, 'userEmail')))
        self.current_address_field = WebDriverWait(self.driver, 15).until(EC.visibility_of_element_located((By.ID, 'currentAddress')))
        self.permanent_address_field = WebDriverWait(self.driver, 15).until(EC.visibility_of_element_located((By.ID, 'permanentAddress')))
        self.submit_button = WebDriverWait(self.driver, 15).until(EC.element_to_be_clickable((By.ID, "submit")))


        self.name_field.send_keys(name)
        self.email_field.send_keys(email)
        self.current_address_field.send_keys(c_address)
        self.permanent_address_field.send_keys(p_address)
        self.submit_button.click()


    def download(self):
        #navigate to download page and download sample file
        download_upload_button = WebDriverWait(self.driver,15).until(EC.element_to_be_clickable((By.ID, "item-7")))
        download_upload_button.click()

        download_button = WebDriverWait(self.driver, 15).until(EC.element_to_be_clickable((By.ID, "downloadButton")))
        download_button.click()


    def close(self):
        self.driver.quit()


if __name__ == "__main__":
    web_auto = WebAuto()
    web_auto.login("seanpryde", "Password!123")
    web_auto.fill_text_fields(name = 'P Sherman',
                              email = 'PSherman123@SHerman.com',
                              c_address = 'P Sherman, 42 Wallaby Way, Sydney',
                              p_address = 'P Sherman, 42 Wallaby Way, Sydney, Australia, AU45 7TX')
    web_auto.download()
    web_auto.close()
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common import keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By


#load options
chrome_options = Options()
#chrome_options.add_argument("-- disable-search-engine-choice-screen")

#load webdriver
service = Service("chromedriver-win32/chromedriver.exe")
driver = webdriver.Chrome(options = chrome_options, service = service)
driver.get("https://demoqa.com/login")


#locate username and password fields and login button
username_field = WebDriverWait(driver, 15).until(EC.visibility_of_element_located((By.ID, "userName")))
password_field = WebDriverWait(driver, 15).until(EC.visibility_of_element_located((By.ID, "password")))
login_button = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.ID, "login")))

#fill in username and password and click login button
username_field.send_keys("seanpryde")
password_field.send_keys("Password!123")
login_button.click()


#locate elements dropdown and text box element
elements_button = WebDriverWait(driver,15 ).until(EC.visibility_of_element_located((By.XPATH, '//*[@id="app"]/div/div/div/div[1]/div/div/div[1]/span/div')))
elements_button.click()

text_box_button = WebDriverWait(driver,15).until(EC.visibility_of_element_located((By.XPATH,'//*[@id="item-0"]')))
text_box_button.click()


#locate text box fields
name_field = WebDriverWait(driver,15).until(EC.visibility_of_element_located((By.ID, "userName")))
email_field = WebDriverWait(driver,15).until(EC.visibility_of_element_located((By.ID, 'userEmail')))
current_address_field = WebDriverWait(driver, 15).until(EC.visibility_of_element_located((By.ID, 'currentAddress')))
permanent_address_field = WebDriverWait(driver, 15).until(EC.visibility_of_element_located((By.ID, 'permanentAddress')))
submit_button = WebDriverWait(driver,15).until(EC.element_to_be_clickable((By.ID, "submit")))


#fill in text box fields
name = 'P Sherman'
email = 'PSherman123@SHerman.com'
c_address = 'P Sherman, 42 Wallaby Way, Sydney'
p_address = 'P Sherman, 42 Wallaby Way, Sydney, Australia, AU45 7TX'

name_field.send_keys(name)
email_field.send_keys(email)
current_address_field.send_keys(c_address)
permanent_address_field.send_keys(p_address)
submit_button.click()

input("Press ENTER to close down...")
driver.quit()
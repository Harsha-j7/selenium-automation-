from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
ser_obj=Service("C:/Users/harsh/Desktop/Drivers/chromedriver.exe")
driver=webdriver.Chrome(service=ser_obj)

driver.get("https://opensource-demo.orangehrmlive.com/")
driver.maximize_window()

import time
time.sleep(5)

driver.find_element(By.NAME,"username").send_keys("Admin")
driver.find_element(By.NAME,"password").send_keys("admin123")
driver.find_element(By.CLASS_NAME,"oxd-button").click()

#check if login was succcesful---
act_title=driver.title
exp_title="OrangeHRM"
if act_title==exp_title:
    print("login is successfull")
else:
    print("login is failed")

time.sleep(5)

#=----second page---
#driver.find_element(By.CSS_SELECTOR,"input[placeholder=Search]").send_keys("Leave")
#time.sleep(5)

#------number of links in the page
links=driver.find_elements(By.CLASS_NAME,"oxd-main-menu-item-wrapper")
print(len(links))


from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

service = Service(executable_path ="../chromedriver.exe")

driver = webdriver.Chrome(service = service)

driver.get("https://ozh.github.io/cookieclicker/")


cookies_id = "cookies"
product_price_prefix = "productPrice"
product = "product"



WebDriverWait(driver, 5).until(
    EC.presence_of_element_located((By.ID, "langSelect-EN"))
)

language_selector = driver.find_element(By.ID, "langSelect-EN")
language_selector.click()



WebDriverWait(driver, 5).until(
    EC.presence_of_element_located((By.ID, "bigCookie"))
)

big_cookie = driver.find_element(By.ID, "bigCookie")




while True:
    big_cookie.click()
    cookies_count = driver.find_element(By.ID, cookies_id).text.split(" ")[0]
    cookies_count = int(cookies_count.replace(",", ""))

    for i in range(4):
        n_product_price = driver.find_element(By.ID, product_price_prefix + str(i)).text.replace(",", "")

        if not n_product_price.isdigit():
            continue
        n_product_price = int(n_product_price)

        if cookies_count >= n_product_price:
            product_box = driver.find_element(By.ID, product + str(i))
            product_box.click()

            break


driver.quit()
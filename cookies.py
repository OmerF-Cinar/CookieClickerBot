from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=chrome_options)

driver.get("https://cookieclicker.ee/")

language = WebDriverWait(driver, 10).until(
    EC.visibility_of_element_located((By.ID, "promptContentChangeLanguage"))
)
lang_en = language.find_element(By.CSS_SELECTOR, value="div#langSelect-EN")
lang_en.click()

cookie = WebDriverWait(driver, 11).until(
    EC.visibility_of_element_located((By.CSS_SELECTOR, "div#cookieAnchor button#bigCookie"))
)

while True:
    cookie.click()

    amount_of_cookies = driver.find_element(By.CSS_SELECTOR, "div#cookies")
    amount_cookies = int(amount_of_cookies.text.split()[0])

    addon_price = driver.find_element(By.CSS_SELECTOR, "div.content span.price")
    amount_addon = int(addon_price.text)

    if amount_cookies >= amount_addon:
        product_unlocked = driver.find_element(By.CSS_SELECTOR, "div.product.unlocked.enabled")
        product_unlocked.click()


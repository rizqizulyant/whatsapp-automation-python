import time
import random
import pandas as pd

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

import config

def load_data():
    return pd.read_csv(config.CSV_FILE)

def setup_driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    return webdriver.Chrome(options=options)

def send_message(driver, nomor, pesan):
    driver.get(f"https://web.whatsapp.com/send?phone={nomor}&text={pesan}")
    time.sleep(8)

    box = WebDriverWait(driver, 30).until(
        EC.presence_of_element_located(
            (By.XPATH, '//footer//div[@contenteditable="true"]')
        )
    )
    box.send_keys(Keys.ENTER)

def main():
    data = load_data()
    driver = setup_driver()

    driver.get("https://web.whatsapp.com")
    input("Scan QR lalu tekan ENTER...")

    for _, row in data.iterrows():
        send_message(driver, row["nomor"], row["pesan"])
        time.sleep(random.uniform(config.DELAY_MIN, config.DELAY_MAX))

    print("Selesai")

if __name__ == "__main__":
    main()

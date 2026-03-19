from pathlib import Path

from selenium import webdriver
from selenium.webdriver.common.by import By


BASE_DIR = Path(__file__).parent

driver = webdriver.Chrome()

driver.get("https://peps.python.org/pep-0020/")

h2_text = driver.find_element(By.CSS_SELECTOR, "section#the-zen-of-python h2").text

zen_block = driver.find_element(By.CLASS_NAME, "highlight-text").text

text = h2_text + "\n\n" + zen_block

with open(BASE_DIR / "text.txt", "w", encoding="utf-8") as f:
    f.write(text)

driver.close()

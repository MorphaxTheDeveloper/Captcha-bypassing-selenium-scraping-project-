from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
import time
import requests
import urllib.parse
import base64
import os
import base64
import cv2
from google.cloud import vision
import numpy as np
from selenium.webdriver.support.ui import Select
from selenium.common.exceptions import NoSuchElementException
from telegram import Bot
import asyncio
import requests


PATH = r"chromedriver.exe PATH"
TOKEN = 'telegram bot token'
CHAT_ID = "chat id"
url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"

service = Service(PATH)
driver = webdriver.Chrome(service=service)
driver.get("https://example.com")

captcha_base64 = driver.find_element(By.CLASS_NAME, "imageCaptcha").get_attribute("src")
clean_base64 = captcha_base64.split(",")[1]

os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = r"Google cloud credential file"
client = vision.ImageAnnotatorClient()

input_base64 = clean_base64

img_data = base64.b64decode(input_base64)
np_arr = np.frombuffer(img_data, np.uint8)
img = cv2.imdecode(np_arr, cv2.IMREAD_COLOR)

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
gray_eq = cv2.equalizeHist(gray)
blurred = cv2.GaussianBlur(gray_eq, (5,5), 0)
_, thresh = cv2.threshold(blurred, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (3,3))
opened = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, kernel, iterations=1)

_, buffer = cv2.imencode('.png', opened)
processed_base64 = base64.b64encode(buffer).decode('utf-8')

image = vision.Image(content=base64.b64decode(processed_base64))

response = client.text_detection(image=image)
texts = response.text_annotations

if texts:
    print("Text:")
    print(texts[0].description)
else:
    print("No text")

if response.error.message:
    raise Exception(f"Google Vision API error: {response.error.message}")


time.sleep(0.2)

input_element = driver.find_element(By.CLASS_NAME, "form-control")
input_element.send_keys(texts[0].description)
time.sleep(0.2)

input_element.send_keys(Keys.ENTER)

time.sleep(2)

select_element = driver.find_element(By.ID, "city")
select = Select(select_element)
select.select_by_value("7")

time.sleep(1)


select_element2 = driver.find_element(By.ID, "office")
select2 = Select(select_element2)
select2.select_by_value("3")

time.sleep(1)

select_element3 = driver.find_element(By.ID, "getapplicationtype")
select3 = Select(select_element3)
select3.select_by_value("4")

time.sleep(1)

select_element4 = driver.find_element(By.ID, "officetype")
select4 = Select(select_element4)
select4.select_by_value("1")

time.sleep(2)

select_element5 = driver.find_element(By.ID, "totalPerson")
select5 = Select(select_element5)
select5.select_by_value("1")

time.sleep(1)

try:
    element = driver.find_element(By.CSS_SELECTOR, ".alert.alert-danger.text-left")
    print("appointment closed")
except NoSuchElementException:
    print("appointment active")
    
    params = {
        "chat_id": CHAT_ID,
        "text": "appointment is active right now"
    }
    response = requests.get(url, params=params)

time.sleep(5)


driver.quit



import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

from bs4 import BeautifulSoup
import requests

import os
from dotenv import load_dotenv
load_dotenv()

USERNAME = os.environ.get("user_name")
PASSWORD = os.environ.get("pass_word")


LINK_TO_FORM = "https://docs.google.com/forms/d/e/1FAIpQLSeGW5b7D5qHoj4_1dl3h6Rzdm-bAA834MXNrOgzTYpnWIyGpA/viewform?usp=header"
LINK_TO_FORM_EDITING = "https://docs.google.com/forms/d/1OAFBUbHIW1MeHGUgwrdylQjewY-71-A_p-IESw3rtj0/edit#responses"
SITE_URL = "https://appbrewery.github.io/Zillow-Clone/"
headers = {
    "Accept-Language" : "en-US,en;q=0.5",
    "User-Agent" : "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:134.0) Gecko/20100101 Firefox/134.0",
    }
response = requests.get(SITE_URL,headers=headers)
# print(response.text)
zillow_clone_page = response.text

soup = BeautifulSoup(zillow_clone_page,"html.parser")
print(soup.prettify())
list_of_rents = []
rents = soup.select(".PropertyCardWrapper__StyledPriceLine")
for rent in rents:
    rent_in_dollars = rent.getText().replace("/mo","").split("+")[0]
    list_of_rents.append(rent_in_dollars)
print(list_of_rents)

all_address = soup.find_all(name = "address")
list_of_address = [address.string.replace("|","").strip() for address in all_address]
print(list_of_address)

links= soup.select("div .StyledPropertyCardDataWrapper a")
# links = soup.find_all(name = "a")
list_of_links =[link.get("href") for link in links]
print(list_of_links)
print(f"links:{len(list_of_links)},add:{len(list_of_address)},rent:{len(list_of_rents)}")

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)
chrome_options.add_argument("disable-infobars")
chrome_options.add_argument("start-maximized")
chrome_options.add_argument("disable-dev-shm-usage")
chrome_options.add_argument("no-sandbox")
chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
chrome_options.add_argument("disable-blink-features=AutomationControlled")


driver = webdriver.Chrome(chrome_options)
driver.get(LINK_TO_FORM)

# """
# <input type="email" class="whsOnd zHQkBf" jsname="YPqjbf" autocomplete="username webauthn" spellcheck="false" tabindex="0" aria-label="Email or phone" name="identifier" value="" aria-disabled="false" autocapitalize="none" id="identifierId" dir="ltr" data-initial-dir="ltr" data-initial-value="">
# """
#
# mail = driver.find_element(By.ID,value="identifierId" )
# mail.send_keys(USERNAME,Keys.ENTER)
#
# time.sleep(10)
# """
# <input type="password" class="whsOnd zHQkBf" jsname="YPqjbf" autocomplete="current-password" spellcheck="false" tabindex="0" aria-label="Enter your password" name="Passwd" aria-disabled="false" autocapitalize="off" data-initial-value="">
# """
# pass_word = driver.find_element(By.NAME,value="Passwd")  #pass_word = await driver.findElement(By.xpath("//input[@name='password']"));
# pass_word.send_keys(PASSWORD,Keys.ENTER)


"""
<input type="text" class="whsOnd zHQkBf" jsname="YPqjbf" autocomplete="off" tabindex="0" aria-labelledby="i1 i4" aria-describedby="i2 i3" aria-disabled="false" required="" dir="auto" data-initial-dir="auto" data-initial-value="">
"""

# for i in range(len(links)):
for i in range(2):
    rent_ques = driver.find_element(By.XPATH,"//input[@class='whsOnd zHQkBf']")
    rent_ques.send_keys(list_of_rents[i],Keys.TAB)
#
#
# # """
# # <input type="text" class="whsOnd zHQkBf" jsname="YPqjbf" autocomplete="off" tabindex="0" aria-labelledby="i6 i9" aria-describedby="i7 i8" aria-disabled="false" required="" dir="auto" data-initial-dir="auto" data-initial-value="">
# # """
    link_ques = driver.find_element(By.XPATH,"//*[@id='mG61Hd']/div[2]/div/div[2]/div[2]/div/div/div[2]/div/div[1]/div/div[1]/input")
    link_ques.send_keys(list_of_links[i],Keys.TAB)

    time.sleep(2)

    address_ques = driver.find_element(By.XPATH,"//*[@id='mG61Hd']/div[2]/div/div[2]/div[3]/div/div/div[2]/div/div[1]/div/div[1]/input")
    address_ques.send_keys(list_of_address[i],Keys.ENTER)

    submit = driver.find_element(By.XPATH,"//span[contains(text(),'Submit')]")
    submit.click()

    another_response = driver.find_element(By.XPATH,"//a[contains(text(),'Submit another response')]")
    another_response.click()
print("All responses updated")

time.sleep(10)


driver.get(LINK_TO_FORM_EDITING)

to_sheets = driver.find_element(By.XPATH,"//span[contains(text(),'Link to Sheets')]")
to_sheets.click()
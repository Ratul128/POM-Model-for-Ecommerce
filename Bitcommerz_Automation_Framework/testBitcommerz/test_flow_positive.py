import json
import os
import random
import requests
from Bitcommerz_Automation_Framework.pages_bitcommerz.signupPage_bitcommerz import Signup_page_bitcommerz
from Bitcommerz_Automation_Framework.pages_bitcommerz.loginPage_bitcmrz import LoginPage_bitcmrz
from Bitcommerz_Automation_Framework.utils_bitcmrz.helpers import wait_time

BASE_URL=os.getenv("BASE_URL")

def test_signup_flow(browser):
    data=json.load(open("/Users/nurulamin/Desktop/Automation/AutomationBBT/Bitcommerz_Automation_Framework/data_bitcommerz/testdata.json"))["valid_user"]

    response = requests.get ( "https://random-word-api.herokuapp.com/word" )
    random_word = response.json ( )[ 0 ]
    random_name = f'{data["name"]} {random_word}'
    random_email=f'{data["email1"]}{random_word}{data["email2"]}'
    random_phone=f'{data["phone"]}{random.randint(1000,9999)}'

    #signUp
    signup=Signup_page_bitcommerz(browser)
    signup.open(f"{BASE_URL}/auth/register")
    wait_time(2)
    signup.register_user(random_name, random_email, random_phone, data["password"])
    wait_time(2)

    print(f"User Credential:\n  User Name: {random_name}\n  User Email: {random_email}\n  User Phone: {random_phone}\n  User Password: {data["password"]}")

    assert data["name"] in signup.mouse_hover_on_user_name()
    wait_time(3)

    #login
    '''login=LoginPage_bitcmrz(browser)
    login.open(f"{BASE_URL}/auth/register/login")
    login.login_user(data["email"],data["password"])
    wait(3)'''



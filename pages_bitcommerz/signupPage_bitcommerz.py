import time
from selenium.webdriver.common.by import By
from Bitcommerz_Automation_Framework.pages_bitcommerz.basePageBitcommerz import Base_page
from selenium.webdriver import ActionChains
from Bitcommerz_Automation_Framework.utils_bitcmrz.helpers import wait_time
from selenium.common.exceptions import TimeoutException

class Signup_page_bitcommerz(Base_page):
    name_locator=(By.XPATH,'//*[@id="__next"]/div/main/div/div/form/div[1]/div/input')
    email_locator=(By.XPATH,'//*[@id="__next"]/div/main/div/div/form/div[2]/div/input')
    phone_locator=(By.XPATH,'//*[@id="__next"]/div/main/div/div/form/div[3]/div/input')
    password_locator=(By.XPATH,'//html/body/div[1]/div/main/div/div/form/div[4]/div/div/div[2]/input')
    confirm_password_locator=(By.XPATH, '/html/body/div[1]/div/main/div/div/form/div[5]/div/div/div[2]/input')
    signup_button_locator=(By.XPATH,'//*[@id="__next"]/div/main/div/div/form/button')

    icon_hover_locator =(By.CSS_SELECTOR,"#__next > div > div.top-bg-color.bottom-bg-color.top-text-color.bottom-text-color > div.Header1_Header__jytQU > div.Header1_HeaderTop__LNUrJ.header-top > div > div.Header1_right__Ag6_v > div.Header1_buttons__tmuK9 > div:nth-child(2) > a > div > button > svg")
    user_name_locator =(By.CSS_SELECTOR,"#__next > div > div.top-bg-color.bottom-bg-color.top-text-color.bottom-text-color > div.Header1_Header__jytQU > div.Header1_HeaderTop__LNUrJ.header-top > div > div.Header1_right__Ag6_v > div.Header1_buttons__tmuK9 > div:nth-child(2) > div > button.Header_titleBtn__wDh9d")

    # Error message locators - trying multiple common patterns
    phone_error_message_locator = (By.XPATH, '//*[@id="__next"]/div/main/div/div/form/p')
    phone_error_div_locator = (By.XPATH, "//div[contains(@class, 'error') or contains(@class, 'alert') or contains(@class, 'message')]")

    email_error_message_locator=(By.XPATH,'//*[@id="__next"]/div/main/div/div/form/p')

    def register_user(self,name,email,phone,password):
        '''#--------need to remove-------
        self.open("https://shodaipati.bitcommerz.store/auth/register")
        #-----------------------------'''
        self.type(self.name_locator,name)
        self.type(self.email_locator,email)
        self.type(self.phone_locator,phone)
        self.type(self.password_locator,password)
        self.type(self.confirm_password_locator,password)
        wait_time()
        self.click(self.signup_button_locator)
        wait_time(3)

    def mouse_hover_on_user_name(self):
        icon=self.find(self.icon_hover_locator)
        actions=ActionChains(self.driver)
        wait_time()
        actions.move_to_element(icon).perform()
        wait_time()

        user_name=self.get_text(self.user_name_locator)
        return user_name

    def get_phone_error_message(self):
        """Get error message displayed on the page"""
        try:
            phone_error_element = self.find(self.phone_error_message_locator)
            return phone_error_element.text
        except TimeoutException:
            try:
                # Try alternative locator
                error_element = self.find(self.phone_error_div_locator)
                return error_element.text
            except TimeoutException:
                return None

    def is_phone_error_message_displayed(self, expected_message):
        """Check if specific error message is displayed"""
        try:
            error_text = self.get_phone_error_message()
            if error_text and expected_message.lower() in error_text.lower():
                return True
            return False
        except:
            return False

    def get_email_error_message(self):
        """Get error message displayed on the page"""
        email_error_element = self.find(self.email_error_message_locator)
        return email_error_element.text

    def is_email_error_message_displayed(self, expected_message):
        """Check if specific error message is displayed"""
        try:
            error_text = self.get_email_error_message()
            if error_text and expected_message.lower() in error_text.lower():
                return True
            return False
        except:
            return False

'''if __name__=="__main__":
    obj=Signup_page_bitcommerz()
    obj.register_user("Ratul_Bitcommerz","ratulqabbt953@gmail.com","01680357200","ratul1234")
    obj.mouse_hover_on_user_name()'''


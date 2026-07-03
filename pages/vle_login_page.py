# import allure
# from selenium.webdriver.common.by import By
# from pages.base_page import BasePage
#
#
# class LoginPage(BasePage):
#     """
#     Page Object for Login Page
#     """
#
#     # Locators
#     LOGIN_BTN = (By.XPATH, "//span[text()='Login']")
#     EMAIL_ID = (By.ID, "CustomerEmail")
#     PWD_INPUT = (By.ID, "CustomerPassword")
#     SIGNIN_BTN = (By.XPATH, "//button[text()='Sign In']")
#
#     @allure.step("Click Login Button")
#     def click_login_button(self):
#         self.click(self.LOGIN_BTN)
#
#     @allure.step("Enter Email ID")
#     def enter_email_id(self, email):
#         self.send_keys(self.EMAIL_ID, email)
#
#     @allure.step("Enter Password")
#     def enter_pwd_id(self, password):
#         self.send_keys(self.PWD_INPUT, password)
#
#     @allure.step("Click Sign In Button")
#     def click_signin_btn(self):
#         self.click(self.SIGNIN_BTN)

from pages.base_page import BasePage

class Login(BasePage):
    Login_Btn = ('xpath','(//a[@title="Login"])[1]')
    Email_id = ('id','[id="input-email"]')
    Password = ('id','[id="input-password"]')
    Login_page = ('xpath','//button[@type="submit"]')

def click_
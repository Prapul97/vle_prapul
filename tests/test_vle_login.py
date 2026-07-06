from time import sleep

import allure
import pytest
from pages.vle_login_page import Login_Page
from tests.base_test import BaseTest
from config.environment import Environment



@allure.feature("Login")
class Test_Login(BaseTest):

    @allure.story("Successful Login")
    def test_successful_login(self):

        env = Environment("Vlebazaar")
        self.driver.get(env.get_base_url())
        login = Login_Page(self.driver)
        login.login_vle(env.get_username(),env.get_password())
        sleep(30)

        assert "Account Login" in self.driver.title

    # def test_successful_login(self):
    #     env = Environment("Vlebazaar")
    #     self.driver.get(env.get_base_url())
    #
    #     login = Login_Page(self.driver)
    #     login.login_vle(env.get_username(), env.get_password())
    #
    #     assert self.driver.title == "My Account"
# from itertools import product
from selenium import webdriver
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.common.keys import Keys

from pages.base_page import BasePage

class Search_bar(BasePage): #make Search_bar inherit from the basepage

#     '''
# Page Object for Vlebazaar search_bar(vlebazaar.in)
# '''

    search_bar_input=('id','search-input-el')

    def search_bar(self,product_name):
        self.send_keys(self.search_bar_input,product_name)
        text_box = self.wait.until(ec.element_to_be_clickable(self.search_bar_input))
        text_box.send_keys(Keys.ENTER)

#
# import allure
# from selenium.webdriver.common.keys import Keys
# from pages.base_page import BasePage
#
# class Search_bar(BasePage):
#     """
#     Page Object for Vlebazaar Search Page
#     """
#     search_bar_input = ("id", "search-input-el")
#     @allure.step("Searching for product: {product_name}")
#     def search_bar(self, product_name):
#         self.send_keys(self.search_bar_input, product_name)
#         self.driver.find_element(*self.search_bar_input).send_keys(Keys.ENTER)

    
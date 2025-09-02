import pytest
from selenium import webdriver
from data import TestData

@pytest.fixture()
def driver():
    driver = webdriver.Firefox()
    driver.get(TestData.scooter_address)
    driver.maximize_window()
    yield driver
    driver.quit()
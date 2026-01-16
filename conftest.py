import pytest
from selenium import webdriver

@pytest.fixture(params=["chrome"])
def driver(request):
    if request.param == "chrome":
        driver = webdriver.Chrome()

    driver.maximize_window()
    driver.implicitly_wait(10)
    yield driver
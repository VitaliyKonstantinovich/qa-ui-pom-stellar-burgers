import pytest

from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions

from data.urls import BASE_URL


def pytest_addoption(parser):
    parser.addoption(
        '--browser',
        action='store',
        default='chrome',
        help='Browser for tests: chrome or firefox'
    )


@pytest.fixture
def driver(request):
    browser = request.config.getoption('--browser')

    if browser == 'chrome':
        options = ChromeOptions()
        driver = webdriver.Chrome(options=options)
    elif browser == 'firefox':
        options = FirefoxOptions()
        driver = webdriver.Firefox(options=options)
    else:
        raise ValueError('Browser should be chrome or firefox')

    driver.maximize_window()
    driver.get(BASE_URL)

    yield driver

    driver.quit()
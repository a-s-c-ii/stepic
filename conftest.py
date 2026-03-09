import pytest
from selenium import webdriver
from selenium.webdriver.firefox.options import Options

def pytest_addoption(parser):
    parser.addoption('--language', action='store', default=None,
                     help="Choose language: ru, en, fr, es, etc.")

@pytest.fixture
def browser(request):
    user_language = request.config.getoption("language")
    
    if user_language is None:
        raise pytest.UsageError("--language should be set (e.g., --language=es)")

    options = Options()
    options.set_preference("intl.accept_languages", user_language)
    
    print(f"\nstart firefox browser for test with {user_language} language..")
    browser = webdriver.Firefox(options=options)
    
    yield browser
    
    print("\nquit browser..")
    browser.quit()

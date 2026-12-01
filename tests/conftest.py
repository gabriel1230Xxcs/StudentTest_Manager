
import threading
import time
import pytest

from werkzeug.serving import make_server
from app import app
from database import get_db, init_db
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@pytest.fixture(scope="session", autouse=True)
def live_server():
    init_db()

    server = make_server("127.0.0.1", 5001, app)
    thread = threading.Thread(
        target=server.serve_forever,
        daemon=True
    )
    thread.start()

    time.sleep(1)

    yield "http://127.0.0.1:5001"

    server.shutdown()
    thread.join(timeout=3)


@pytest.fixture
def browser():
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--window-size=1440,1000")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(3)

    yield driver

    driver.quit()


@pytest.fixture(autouse=True)
def clean_students():
    init_db()

    db = get_db()
    db.execute("DELETE FROM students")
    db.commit()
    db.close()


@pytest.fixture
def base_url(live_server):
    return live_server


@pytest.fixture
def login_as_admin(browser, base_url):
    browser.get(base_url + "/login")

    browser.find_element(By.ID, "username").send_keys("admin")
    browser.find_element(By.ID, "password").send_keys("Admin123!")

    browser.find_element(By.ID, "login-button").click()

    WebDriverWait(browser, 10).until(
        EC.url_contains("/dashboard")
    )

    return browser

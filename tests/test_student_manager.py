
from pathlib import Path

from selenium.webdriver.common.by import By

CAPTURE_DIR = Path(__file__).resolve().parents[1] / "reports" / "capturas"
CAPTURE_DIR.mkdir(parents=True, exist_ok=True)


def capture(driver, name):
    driver.save_screenshot(str(CAPTURE_DIR / f"{name}.png"))


def add_student(driver, name="Ana Pérez", email="ana@example.com", age="21"):
    driver.get("http://127.0.0.1:5001/students/new")
    driver.find_element(By.ID, "name").send_keys(name)
    driver.find_element(By.ID, "email").send_keys(email)
    driver.find_element(By.ID, "age").send_keys(age)
    driver.find_element(By.ID, "save-student").click()


# HU-01: Inicio de sesión

def test_hu01_login_camino_feliz(browser, base_url):
    browser.get(base_url + "/login")
    browser.find_element(By.ID, "username").send_keys("admin")
    browser.find_element(By.ID, "password").send_keys("Admin123!")
    browser.find_element(By.ID, "login-button").click()

    assert "dashboard" in browser.current_url
    capture(browser, "HU01_login_exitoso")


def test_hu01_login_negativo(browser, base_url):
    browser.get(base_url + "/login")
    browser.find_element(By.ID, "username").send_keys("admin")
    browser.find_element(By.ID, "password").send_keys("incorrecta")
    browser.find_element(By.ID, "login-button").click()

    assert "login" in browser.current_url
    assert "incorrectos" in browser.find_element(By.ID, "flash-message").text
    capture(browser, "HU01_login_invalido")


def test_hu01_login_limite(browser, base_url):
    browser.get(base_url + "/login")
    browser.find_element(By.ID, "username").send_keys("x" * 80)
    browser.find_element(By.ID, "password").send_keys("x" * 120)
    browser.find_element(By.ID, "login-button").click()

    assert "login" in browser.current_url
    capture(browser, "HU01_login_limite")


# HU-02: Crear estudiante

def test_hu02_crear_camino_feliz(login_as_admin):
    add_student(login_as_admin)

    assert "registrado correctamente" in login_as_admin.find_element(By.ID, "flash-message").text
    assert "ana@example.com" in login_as_admin.page_source
    capture(login_as_admin, "HU02_crear_exitoso")


def test_hu02_crear_negativo(login_as_admin):
    login_as_admin.get("http://127.0.0.1:5001/students/new")
    login_as_admin.find_element(By.ID, "name").send_keys("Luis")
    login_as_admin.find_element(By.ID, "email").send_keys("correo-invalido")
    login_as_admin.find_element(By.ID, "age").send_keys("21")
    login_as_admin.find_element(By.ID, "save-student").click()

    assert "válido" in login_as_admin.find_element(By.ID, "flash-message").text
    capture(login_as_admin, "HU02_crear_negativo")


def test_hu02_crear_limite(login_as_admin):
    add_student(login_as_admin, "Nombre " + "A" * 73, "limite@example.com", "100")

    assert "limite@example.com" in login_as_admin.page_source
    capture(login_as_admin, "HU02_crear_limite")


# HU-03: Consultar estudiantes

def test_hu03_consultar_camino_feliz(login_as_admin):
    add_student(login_as_admin)
    login_as_admin.get("http://127.0.0.1:5001/students")

    assert "ana@example.com" in login_as_admin.page_source
    capture(login_as_admin, "HU03_consultar_exitoso")


def test_hu03_consultar_negativo(login_as_admin):
    login_as_admin.get("http://127.0.0.1:5001/students?q=no-existe-999")

    assert "No hay estudiantes" in login_as_admin.page_source
    capture(login_as_admin, "HU03_busqueda_sin_resultados")


def test_hu03_consultar_limite(login_as_admin):
    add_student(login_as_admin, "Estudiante " + "Z" * 60, "busqueda@example.com", "16")
    login_as_admin.get("http://127.0.0.1:5001/students?q=" + ("Z" * 60))

    assert "busqueda@example.com" in login_as_admin.page_source
    capture(login_as_admin, "HU03_consultar_limite")


# HU-04: Actualizar estudiante

def test_hu04_actualizar_camino_feliz(login_as_admin):
    add_student(login_as_admin)
    login_as_admin.get("http://127.0.0.1:5001/students")
    login_as_admin.find_element(By.LINK_TEXT, "Editar").click()

    name = login_as_admin.find_element(By.ID, "name")
    name.clear()
    name.send_keys("Ana Pérez Actualizada")
    login_as_admin.find_element(By.ID, "save-student").click()

    assert "actualizado correctamente" in login_as_admin.find_element(By.ID, "flash-message").text
    assert "Ana Pérez Actualizada" in login_as_admin.page_source
    capture(login_as_admin, "HU04_actualizar_exitoso")


def test_hu04_actualizar_negativo(login_as_admin):
    add_student(login_as_admin)
    login_as_admin.get("http://127.0.0.1:5001/students")
    login_as_admin.find_element(By.LINK_TEXT, "Editar").click()

    email = login_as_admin.find_element(By.ID, "email")
    email.clear()
    email.send_keys("no-es-correo")
    login_as_admin.find_element(By.ID, "save-student").click()

    assert "válido" in login_as_admin.find_element(By.ID, "flash-message").text
    capture(login_as_admin, "HU04_actualizar_negativo")


def test_hu04_actualizar_limite(login_as_admin):
    add_student(login_as_admin)
    login_as_admin.get("http://127.0.0.1:5001/students")
    login_as_admin.find_element(By.LINK_TEXT, "Editar").click()

    age = login_as_admin.find_element(By.ID, "age")
    age.clear()
    age.send_keys("16")
    login_as_admin.find_element(By.ID, "save-student").click()

    assert "actualizado correctamente" in login_as_admin.find_element(By.ID, "flash-message").text
    capture(login_as_admin, "HU04_actualizar_limite")


# HU-05: Eliminar estudiante

def test_hu05_eliminar_camino_feliz(login_as_admin):
    add_student(login_as_admin)
    login_as_admin.get("http://127.0.0.1:5001/students")
    login_as_admin.execute_script("window.confirm = () => true")
    login_as_admin.find_element(By.XPATH, "//button[normalize-space()='Eliminar']").click()

    assert "eliminado correctamente" in login_as_admin.find_element(By.ID, "flash-message").text
    assert "ana@example.com" not in login_as_admin.page_source
    capture(login_as_admin, "HU05_eliminar_exitoso")


def test_hu05_eliminar_negativo(login_as_admin):
    login_as_admin.get("http://127.0.0.1:5001/students")

    assert "No hay estudiantes" in login_as_admin.page_source
    capture(login_as_admin, "HU05_lista_vacia")


def test_hu05_eliminar_limite(login_as_admin):
    add_student(login_as_admin, "Edad mínima", "minimo@example.com", "16")
    login_as_admin.get("http://127.0.0.1:5001/students")
    login_as_admin.execute_script("window.confirm = () => true")
    login_as_admin.find_element(By.XPATH, "//button[normalize-space()='Eliminar']").click()

    assert "minimo@example.com" not in login_as_admin.page_source
    capture(login_as_admin, "HU05_eliminar_limite")

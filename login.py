from playwright.sync_api import sync_playwright
from config import (
    IMASTER_URL,
    USUARIO,
    CONTRASENA,
    HEADLESS,
    TIMEOUT
)


def iniciar_navegador():

    playwright = sync_playwright().start()

    browser = playwright.chromium.launch(
        headless=HEADLESS
    )

    context = browser.new_context(
        accept_downloads=True
    )

    page = context.new_page()

    page.set_default_timeout(TIMEOUT)

    print("====================================")
    print("   ROBOT DASHBOARD")
    print("====================================")

    print("Abriendo iMaster...")
    page.goto(IMASTER_URL)

    print("Escribiendo usuario...")
    page.get_by_placeholder(
        "Tenant/Username or username"
    ).fill(USUARIO)

    print("Escribiendo contraseña...")
    page.get_by_placeholder(
        "Password"
    ).fill(CONTRASENA)

    print("Iniciando sesión...")
    page.locator("#submitDataverify").click()

print("Esperando respuesta de iMaster...")

try:
    page.wait_for_load_state(
        "networkidle",
        timeout=60000
    )
except TimeoutError:
    print("La página no llegó a networkidle. Continuando diagnóstico...")

page.wait_for_timeout(5000)

print("====================================")
print("DIAGNÓSTICO DESPUÉS DEL LOGIN")
print("====================================")

print("URL:", page.url)
print("Título:", page.title())

print(
    "Monitoring encontrado:",
    page.get_by_text("Monitoring", exact=True).count()
)

try:
    print("Contenido visible:")
    print(page.locator("body").inner_text()[:5000])
except Exception as e:
    print("No se pudo leer el contenido:", e)

page.screenshot(
    path="diagnostico_login.png",
    full_page=True
)

print("Captura guardada: diagnostico_login.png")
print("====================================")

print("Login procesado.")

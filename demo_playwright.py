
from playwright.sync_api import sync_playwright


def run_login_demo():
    """
    Demonstrate an automated login test using Playwright.
    Uses a local HTML page to avoid external dependencies.
    """

    html = """
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <title>QA Login Demo</title>
    </head>
    <body>
        <h1>Iniciar sesión</h1>

        <form id="login-form">
            <input id="email" type="email" placeholder="Correo">
            <input id="password" type="password" placeholder="Contraseña">
            <button type="submit">Ingresar</button>
        </form>

        <p id="message"></p>

        <script>
            document.getElementById("login-form").addEventListener(
                "submit", function(event) {
                    event.preventDefault();

                    const email = document.getElementById("email").value;
                    const password = document.getElementById("password").value;

                    const message = document.getElementById("message");

                    if (
                        email === "qa@example.com" &&
                        password === "Password123"
                    ) {
                        message.textContent = "Acceso permitido";
                    } else {
                        message.textContent = "Credenciales incorrectas";
                    }
                }
            );
        </script>
    </body>
    </html>
    """

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=True)

        try:
            page = browser.new_page()
            page.set_content(html)

            # Positive login test
            page.locator("#email").fill("qa@example.com")
            page.locator("#password").fill("Password123")
            page.locator("button").click()

            assert page.locator("#message").inner_text() == "Acceso permitido"

            print("[PASS] Login with valid credentials")

            # Negative login test
            page.locator("#email").fill("qa@example.com")
            page.locator("#password").fill("WrongPassword")
            page.locator("button").click()

            assert (
                page.locator("#message").inner_text()
                == "Credenciales incorrectas"
            )

            print("[PASS] Login with invalid credentials")

            page.screenshot(path="login_demo.png")

            print("\nDemo completed successfully.")
            print("Evidence saved: login_demo.png")

        finally:
            browser.close()


if __name__ == "__main__":
    run_login_demo()

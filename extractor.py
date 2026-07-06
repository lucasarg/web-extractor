from playwright.sync_api import sync_playwright


URL = "https://listado.mercadolibre.com.ar/ps5"


def main() -> None:
    with sync_playwright() as p:
        context = p.chromium.launch_persistent_context(
            user_data_dir="./browser-profile",
            headless=False,
        )

        page = context.pages[0]

        response = page.goto(
            URL,
            wait_until="load",
            timeout=60_000,
        )

        print("Waiting for the page...")
        page.wait_for_timeout(10_000)

        print("Status:", response.status if response else "No response")
        print("Title:", repr(page.title()))
        print("URL:", page.url)

        html = page.content()

        print("HTML characters:", len(html))

        with open("page.html", "w", encoding="utf-8") as file:
            file.write(html)

        page.screenshot(
            path="screenshot.png",
            full_page=True,
        )

        input("Press Enter to close the browser...")

        context.close()


if __name__ == "__main__":
    main()

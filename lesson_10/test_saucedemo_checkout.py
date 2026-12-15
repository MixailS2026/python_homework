import allure
from selenium import webdriver
from saucedemo_pages import LoginPage, InventoryPage, CartPage, CheckoutPage


@allure.feature("Оформление заказа в интернет-магазине")
@allure.title("Проверка итоговой стоимости заказа в SauceDemo")
@allure.description(
    "Тест авторизуется под стандартным пользователем, добавляет три товара "
    "в корзину, заполняет данные доставки и проверяет итоговую сумму заказа."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_saucedemo_checkout() -> None:
    """Проверяет расчёт итоговой стоимости при оформлении заказа."""
    with allure.step("Запустить браузер Firefox и развернуть окно"):
        driver = webdriver.Firefox()
        driver.maximize_window()

    try:
        with allure.step(
            "Авторизоваться на сайте под пользователем standard_user"
        ):
            login_page = LoginPage(driver)
            login_page.open()
            login_page.login("standard_user", "secret_sauce")

        with allure.step("Добавить три товара в корзину и перейти в неё"):
            inventory_page = InventoryPage(driver)
            inventory_page.add_item_to_cart("sauce-labs-backpack")
            inventory_page.add_item_to_cart("sauce-labs-bolt-t-shirt")
            inventory_page.add_item_to_cart("sauce-labs-onesie")
            inventory_page.go_to_cart()

        with allure.step("Перейти к оформлению заказа из корзины"):
            cart_page = CartPage(driver)
            cart_page.click_checkout()

        with allure.step(
            "Заполнить данные покупателя и получить итоговую сумму"
        ):
            checkout_page = CheckoutPage(driver)
            checkout_page.fill_shipping_info("Михаил", "Шарамчевский", "65603")
            total_text = checkout_page.get_total_text()

        with allure.step(
            "Проверить, что итоговая сумма равна 'Total: $58.29'"
        ):
            assert total_text == "Total: $58.29", (
                f"Неожиданная сумма: {total_text}"
            )

    finally:
        with allure.step("Закрыть браузер"):
            driver.quit()

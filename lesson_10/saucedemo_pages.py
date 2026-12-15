import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:
    """Класс для работы со страницей авторизации интернет-магазина."""

    def __init__(self, driver: WebDriver) -> None:
        """
        Инициализирует страницу авторизации.

        :param driver: Экземпляр веб-драйвера Selenium.
        :type driver: WebDriver
        :return: None
        :rtype: None
        """
        self.driver = driver
        self.url = "https://www.saucedemo.com"
        self.wait = WebDriverWait(driver, 20)
        self.username_input = (By.ID, "user-name")
        self.password_input = (By.ID, "password")
        self.login_button = (By.ID, "login-button")

    @allure.step("Открыть страницу авторизации SauceDemo")
    def open(self) -> None:
        """
        Открывает главную страницу входа в браузере.

        :return: None
        :rtype: None
        """
        self.driver.get(self.url)

    @allure.step("Авторизоваться под пользователем '{username}'")
    def login(self, username: str, password: str) -> None:
        """
        Вводит логин, пароль и нажимает кнопку входа.

        :param username: Имя пользователя (логин).
        :type username: str
        :param password: Пароль пользователя.
        :type password: str
        :return: None
        :rtype: None
        """
        self.wait.until(
            EC.presence_of_element_located(self.username_input)
        ).send_keys(username)
        self.driver.find_element(*self.password_input).send_keys(password)
        self.driver.find_element(*self.login_button).click()


class InventoryPage:
    """Класс для работы со страницей каталога товаров."""

    def __init__(self, driver: WebDriver) -> None:
        """
        Инициализирует страницу каталога.

        :param driver: Экземпляр веб-драйвера Selenium.
        :type driver: WebDriver
        :return: None
        :rtype: None
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)
        self.cart_link = (By.CSS_SELECTOR, "[data-test='shopping-cart-link']")

    @allure.step("Добавить товар '{item_id}' в корзину")
    def add_item_to_cart(self, item_id: str) -> None:
        """
        Находит кнопку добавления товара по его ID и нажимает её.

        :param item_id: Идентификатор товара в атрибуте кнопки.
        :type item_id: str
        :return: None
        :rtype: None
        """
        button_locator = (By.ID, f"add-to-cart-{item_id}")
        self.wait.until(EC.element_to_be_clickable(button_locator)).click()

    @allure.step("Перейти в корзину")
    def go_to_cart(self) -> None:
        """
        Нажимает на иконку корзины в шапке сайта.

        :return: None
        :rtype: None
        """
        self.driver.find_element(*self.cart_link).click()


class CartPage:
    """Класс для работы со страницей корзины."""

    def __init__(self, driver: WebDriver) -> None:
        """
        Инициализирует страницу корзины.

        :param driver: Экземпляр веб-драйвера Selenium.
        :type driver: WebDriver
        :return: None
        :rtype: None
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)
        self.checkout_button = (By.ID, "checkout")

    @allure.step("Нажать кнопку оформления заказа (Checkout)")
    def click_checkout(self) -> None:
        """
        Ожидает кликабельности кнопки Checkout и нажимает её.

        :return: None
        :rtype: None
        """
        self.wait.until(
            EC.element_to_be_clickable(self.checkout_button)
        ).click()


class CheckoutPage:
    """Класс для работы со страницами оформления заказа."""

    def __init__(self, driver: WebDriver) -> None:
        """
        Инициализирует страницу оформления заказа.

        :param driver: Экземпляр веб-драйвера Selenium.
        :type driver: WebDriver
        :return: None
        :rtype: None
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)
        self.first_name_input = (By.ID, "first-name")
        self.last_name_input = (By.ID, "last-name")
        self.postal_code_input = (By.ID, "postal-code")
        self.continue_button = (By.ID, "continue")
        self.total_label = (By.CSS_SELECTOR, "[data-test='total-label']")

    @allure.step(
        "Заполнить данные доставки: {first_name} {last_name}, "
        "индекс {postal_code}"
    )
    def fill_shipping_info(
        self,
        first_name: str,
        last_name: str,
        postal_code: str
    ) -> None:
        """
        Заполняет форму с личными данными покупателя и переходит далее.

        :param first_name: Имя покупателя.
        :type first_name: str
        :param last_name: Фамилия покупателя.
        :type last_name: str
        :param postal_code: Почтовый индекс.
        :type postal_code: str
        :return: None
        :rtype: None
        """
        self.wait.until(
            EC.presence_of_element_located(self.first_name_input)
        ).send_keys(first_name)
        self.driver.find_element(*self.last_name_input).send_keys(last_name)
        self.driver.find_element(
            *self.postal_code_input
        ).send_keys(postal_code)
        self.driver.find_element(*self.continue_button).click()

    @allure.step("Получить текст итоговой стоимости заказа")
    def get_total_text(self) -> str:
        """
        Ожидает появления блока с итоговой суммой и возвращает его текст.

        :return: Строка с итоговой стоимостью (например, 'Total: $58.29').
        :rtype: str
        """
        return self.wait.until(
            EC.presence_of_element_located(self.total_label)
        ).text

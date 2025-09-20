from pages.base_page import BasePage


class LoginPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.button_accept = page.get_by_role("button", name="Aceitar")
        self.input_user = page.get_by_role("textbox", name="Usuário")
        self.input_password = page.get_by_role("textbox", name="Senha")
        self.button_enter = page.get_by_role("button", name="Entrar")
        self.select_unit = page.get_by_label("Unidade")
        self.button_confirm = page.get_by_role("button", name="Confirmar")

    def log_in(self, user='', password='', unit_value="3"):
        self.input_user.type(user, delay=120)
        self.input_password.type(password, delay=120)
        self.input_password.press("Tab")
        self.button_enter.click()
        self.select_unit.select_option(unit_value)
        self.button_confirm.click()

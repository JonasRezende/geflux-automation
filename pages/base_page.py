class BasePage:
    def __init__(self, page):
        self.page = page

    def access_login_page(self):
        self.page.goto('https://gefluxhml.opus.app.br/#/login')

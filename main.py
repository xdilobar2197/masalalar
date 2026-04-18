# masalalar


class ParolTekshiruvchi:
    def __init__(self, username, password):
        self.username = username
        self.password = password

    def check_password(self, input_password):
        if self.password == input_password:
            return "Kirish muvaffaqiyatli"
        else:
            return "Parol xato"

    def change_password(self, old, new):
        if self.password == old:
            self.password = new
            return "Parol o‘zgartirildi"
        else:
            return "Eski parol noto‘g‘ri"

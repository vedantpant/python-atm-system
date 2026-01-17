class ATM:
    def __init__(self,account, repository, account_id):
        self.account = account
        self.repository = repository
        self.account_id = account_id

    def withdraw_cash(self, amount):
        self.account.withdraw(amount)
        self.repository.save_balance(
            self.account_id,
            self.account.get_balance()
        )

    def deposit_cash(self, amount):
        self.account.deposit(amount)
        self.repository.save_balance(
            self.account_id,
            self.account.get_balance()
        )

    def load_balance(self):
        balance = self.repository.load_balance(self.account_id)
        self.account._balance = balance

    def show_balance(self):
        return self.account.get_balance()
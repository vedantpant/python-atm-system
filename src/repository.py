class AccountRepository:
    def load_balance(self, account_id):
        raise NotImplementedError

    def save_balance(self,account_id, balance):
        raise NotImplementedError
import json
import os

from repository import AccountRepository


class FileAccountRepository(AccountRepository):

    def __init__(self, filename="accounts.json"):
        self.filename = filename
        if not os.path.exists(self.filename):
            with open(self.filename, "w") as f:
                json.dump({}, f)

    def load_balance(self,account_id):
        with open(self.filename, "r") as f:
            data = json.load(f)
        return data.get(account_id, 0)

    def save_balance(self,account_id, balance):
        with open(self.filename, "r") as f:
            data = json.load(f)

        data[account_id] = balance

        with open(self.filename, "w") as f:
            json.dump(data, f)


from abc import ABC, abstractmethod
from src.exceptions import InvalidAmount

class BankAccount(ABC):

    def __init__(self, initial_balance):
        if initial_balance < 0:
            raise InvalidAmount("Initial balance must be positive")
        self._balance = initial_balance

    def get_balance(self):
        return self._balance

    def deposit(self, amount):
        if amount <= 0:
            raise InvalidAmount("Initial balance must be positive")
        self._balance += amount

    @abstractmethod
    def withdraw(self, amount):
        pass
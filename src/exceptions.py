class BankingError(Exception):
    """Base class for exceptions in this module."""
    pass

class InvalidAmount(BankingError):
    pass

class InsufficientFundsError(BankingError):
    pass

class InvalidInterest(BankingError):
    pass
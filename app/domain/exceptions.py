class InsufficientFundsError(Exception):
    """Недостаточно средств у игрока"""

class DuplicateTransactionError(Exception):
    """Транзакция уже была обработана"""
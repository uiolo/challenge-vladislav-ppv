from abc import ABC, abstractmethod
from app.domain.models.money import Money
from app.domain.models.transaction import TypeEnum
from app.domain.models.user import User


class ITransactionRepository(ABC):
    @abstractmethod
    def exists(self, tx_id: str) -> bool:
        """Проверяет, существует ли уже транзакция. EXISTS, LIMIT 1. Легкий и быстрый запрос под process_bet. SRP"""

    @abstractmethod
    def save(self, tx_id: str, type: TypeEnum, user: User, amount: Money) -> None:
        """Сохраняет транзакцию и ее тип в БД"""

    @abstractmethod
    def get_tx(self, tx_id: str) -> dict:
        """Возвращает словарь с полями amount, type, user_id и т.д. Нужна вся инфа по транзе для refund"""
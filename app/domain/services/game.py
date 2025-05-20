from app.domain.models.user import User
from app.domain.models.money import Money
from app.domain.interfaces.repository import ITransactionRepository
from billing import withdraw, deposit, get_user_balance

# Четко разделяем репу, бизнес логику и ручки
class GameTransactionService:
    def __init__(self, tx_repo: ITransactionRepository):
        self.tx_repo = tx_repo

    def process_bet(self, user: User, amount: Money, tx_id: str, game_id: str) -> Money:
        """
        - Проверяет идемпотентность через tx_repo.exists
        - Вызывает withdraw()
        - Сохраняет транзакцию
        - Возвращает новый баланс
        """

    def process_win(self, user: User, amount: Money, tx_id: str, game_id: str) -> Money:
        """
        - Проверяет идемпотентность через tx_repo.exists
        - Вызывает deposit()
        - Сохраняет транзакцию
        - Возвращает новый баланс
        """

    def process_refund(self, user: User, original_tx_id: str, tx_id: str) -> Money:
        """
        - Проверяет существование предыдущей ставки original_tx_id через tx_repo.exists
        - Начисляет обратно сумму
        - Сохраняет транзакцию возврата
        - Возвращает баланс
        """
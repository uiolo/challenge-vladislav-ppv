from app.domain.interfaces.repository import ITransactionRepository
from app.domain.models.money import Money
from app.domain.models.user import User

class PostgresTransactionRepository(ITransactionRepository):
    def __init__(self, db_session):
        """
        Принимает SQLAlchemy сессию
        """

    def exists(self, tx_id: str) -> bool:
        """
        Выполняет SELECT из таблицы транзакций.
        Если транза найдена — возвращает True, иначе False
        """

    def save(self, tx_id: str, user: User, amount: Money, game_id: str) -> None:
        """
        INSERT в таблицу транзакций:
        - id
        - user_id
        - type
        - amount
        - currency
        - game_id
        - timestamp
        """

    def get_tx(self, tx_id: str) -> dict | None:
        """
        SELECT * FROM transactions WHERE id = :tx_id
        Возвращает словарь с полями amount, type, user_id и т.д.
        Тут в идеале мы отдаем модельку под сериализацию, а не dict
        """
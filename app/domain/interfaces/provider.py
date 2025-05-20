from abc import ABC, abstractmethod
from app.domain.models.money import Money
from app.domain.models.user import User

from app.models.endorphina.requests import (
    BetRequest,
    WinRequest,
    RefundRequest
)

from app.models.endorphina.responses import (
    BetResponse,
    WinResponse,
    RefundResponse
)


class IProviderAdapter(ABC):
    @abstractmethod
    def parse_bet(self, data: BetRequest) -> tuple[str, Money, str, User]:
        """
        Преобразует входящий запрос от провайдера в унифицированный набор данных:
        - tx_id
        - ставка (Money)
        - game_id
        - User
        """

    @abstractmethod
    def parse_win(self, data: WinRequest) -> tuple[str, Money, str, User]:
        """
        Преобразует запрос на начисление выигрыша.
        """

    @abstractmethod
    def parse_refund(self, data: RefundRequest) -> tuple[str, str, User]:
        """
        Преобразует запрос возврата ставки.
        Возвращает:
        - tx_id для операции возврата
        - original_tx_id (ID исходной ставки)
        - User
        """

    @abstractmethod
    def build_bet_response(self, user: User, balance: Money, tx_id: str) -> BetResponse:
        """
        Формирует ответ на /bet — включает tx_id и текущий баланс.
        """

    @abstractmethod
    def build_win_response(self, user: User, balance: Money, tx_id: str) -> WinResponse:
        """
        Формирует ответ на /win.
        """

    @abstractmethod
    def build_refund_response(self, user: User, balance: Money, tx_id: str) -> RefundResponse:
        """
        Формирует ответ на /refund.
        """
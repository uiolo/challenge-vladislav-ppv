from app.domain.interfaces.provider import IProviderAdapter
from app.domain.models.user import User
from app.domain.models.money import Money
from app.models.endorphina.requests import BetRequest, WinRequest, RefundRequest
from app.models.endorphina.responses import BetResponse, WinResponse, RefundResponse


class EndorphinaAdapter(IProviderAdapter):
    def parse_bet(self, data: BetRequest) -> tuple[str, Money, str, User]:
        """
        Возвращает:
        - ID транзакции (tx_id)
        - Сумму ставки (Money)
        - Идентификатор игры (game_id)
        - Пользователя (User)
        """

    def parse_win(self, data: WinRequest) -> tuple[str, Money, str, User]:
        """
        Возвращает:
        - ID транзакции (tx_id)
        - Сумму выигрыша (Money)
        - Идентификатор игры (game_id)
        - Пользователя (User)
        """

    def parse_refund(self, data: RefundRequest) -> tuple[str, str, User]:
        """
        Возвращает:
        - Новый tx_id для рефанда
        - original_tx_id — ID ранее выполненной ставки
        - Пользователь (User)
        """

    def build_bet_response(self, user: User, balance: Money, tx_id: str) -> BetResponse:
        """
        Формирует ответ в нужной Endorphina структуре на ставку
        """

    def build_win_response(self, user: User, balance: Money, tx_id: str) -> WinResponse:
        """
        Формирует WinResponse аналогично BetResponse
        """

    def build_refund_response(self, user: User, balance: Money, tx_id: str) -> RefundResponse:
        """
        Формирует RefundResponse аналогично остальным
        """